import base64
import hashlib
import hmac
import json
import time

from django.conf import settings
from django.contrib.auth import get_user_model
from rest_framework import authentication, exceptions


BLACKLISTED_TOKENS = set()


def _b64encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('ascii')


def _b64decode(data: str) -> bytes:
    padding = '=' * (-len(data) % 4)
    return base64.urlsafe_b64decode((data + padding).encode('ascii'))


def create_access_token(user) -> str:
    now = int(time.time())
    payload = {
        'sub': user.id,
        'username': user.username,
        'iat': now,
        'exp': now + settings.JWT_ACCESS_TOKEN_LIFETIME_MINUTES * 60,
    }
    header = {'alg': 'HS256', 'typ': 'JWT'}
    signing_input = '.'.join([
        _b64encode(json.dumps(header, separators=(',', ':')).encode('utf-8')),
        _b64encode(json.dumps(payload, separators=(',', ':')).encode('utf-8')),
    ])
    signature = hmac.new(
        settings.SECRET_KEY.encode('utf-8'),
        signing_input.encode('ascii'),
        hashlib.sha256,
    ).digest()
    return f'{signing_input}.{_b64encode(signature)}'


def blacklist_token(token: str) -> None:
    BLACKLISTED_TOKENS.add(token)


class JWTAuthentication(authentication.BaseAuthentication):
    keyword = 'Bearer'

    def authenticate(self, request):
        auth_header = authentication.get_authorization_header(request).decode('utf-8')
        if not auth_header:
            return None

        parts = auth_header.split()
        if len(parts) != 2 or parts[0] != self.keyword:
            raise exceptions.AuthenticationFailed('Invalid authorization header.')

        token = parts[1]
        if token in BLACKLISTED_TOKENS:
            raise exceptions.AuthenticationFailed('Token has been logged out.')

        try:
            header_b64, payload_b64, signature_b64 = token.split('.')
            signing_input = f'{header_b64}.{payload_b64}'
            expected_signature = hmac.new(
                settings.SECRET_KEY.encode('utf-8'),
                signing_input.encode('ascii'),
                hashlib.sha256,
            ).digest()
            provided_signature = _b64decode(signature_b64)
        except (ValueError, json.JSONDecodeError):
            raise exceptions.AuthenticationFailed('Invalid token.')

        if not hmac.compare_digest(expected_signature, provided_signature):
            raise exceptions.AuthenticationFailed('Invalid token signature.')

        payload = json.loads(_b64decode(payload_b64).decode('utf-8'))
        if payload.get('exp', 0) < int(time.time()):
            raise exceptions.AuthenticationFailed('Token expired.')

        User = get_user_model()
        try:
            user = User.objects.get(id=payload['sub'])
        except User.DoesNotExist:
            raise exceptions.AuthenticationFailed('User not found.')

        return (user, token)
