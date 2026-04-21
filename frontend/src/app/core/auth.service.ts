import { HttpClient } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { BehaviorSubject, Observable, catchError, finalize, map, tap, throwError } from 'rxjs';
import { AuthResponse, User } from './models';

@Injectable({ providedIn: 'root' })
export class AuthService {
  private apiUrl = 'http://127.0.0.1:8000/api';
  private loggedIn = new BehaviorSubject<boolean>(!!localStorage.getItem('food_delivery_token'));
  private currentUser = new BehaviorSubject<User | null>(this.readStoredUser());
  isLoggedIn$ = this.loggedIn.asObservable();
  currentUser$ = this.currentUser.asObservable();
  isAdmin$ = this.currentUser$.pipe(map((user) => !!user?.is_admin));

  constructor(private http: HttpClient) {}

  isAuthenticated(): boolean {
    return !!localStorage.getItem('food_delivery_token');
  }

  login(username: string, password: string): Observable<AuthResponse> {
    return this.http.post<AuthResponse>(`${this.apiUrl}/auth/login/`, { username, password }).pipe(
      tap((response) => this.storeSession(response)),
      catchError((error) => this.handleError(error)),
    );
  }

  register(username: string, email: string, password: string): Observable<AuthResponse> {
    return this.http.post<AuthResponse>(`${this.apiUrl}/auth/register/`, { username, email, password }).pipe(
      tap((response) => this.storeSession(response)),
      catchError((error) => this.handleError(error)),
    );
  }

  logout(): Observable<{ detail: string }> {
    return this.http.post<{ detail: string }>(`${this.apiUrl}/auth/logout/`, {}).pipe(
      catchError(() => throwError(() => new Error('Logout request failed. Local session was cleared.'))),
      finalize(() => {
        localStorage.removeItem('food_delivery_token');
        localStorage.removeItem('food_delivery_user');
        this.loggedIn.next(false);
        this.currentUser.next(null);
      }),
    );
  }

  private storeSession(response: AuthResponse): void {
    localStorage.setItem('food_delivery_token', response.access);
    this.storeUser(response.user);
    this.loggedIn.next(true);
  }

  private storeUser(user: User): void {
    localStorage.setItem('food_delivery_user', JSON.stringify(user));
    this.currentUser.next(user);
  }

  private readStoredUser(): User | null {
    const value = localStorage.getItem('food_delivery_user');
    try {
      return value ? JSON.parse(value) : null;
    } catch {
      return null;
    }
  }

  private handleError(error: any) {
    const detail =
      error?.error?.detail ||
      error?.error?.non_field_errors?.[0] ||
      error?.error?.username?.[0] ||
      error?.error?.password?.[0] ||
      'Request failed. Try again.';
    return throwError(() => new Error(detail));
  }
}
