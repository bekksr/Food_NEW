import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';
import { AuthService } from '../../core/auth.service';
import { NotificationService } from '../../core/notification.service';

@Component({
  selector: 'app-login-page',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './login.html',
  styleUrl: './login.css',
})
export class LoginPage {
  mode: 'login' | 'register' = 'login';
  username = 'demo';
  email = 'demo@example.com';
  password = 'demo1234';
  error = '';
  loading = false;

  constructor(
    private auth: AuthService,
    private notification: NotificationService,
    private router: Router,
  ) {}

  setMode(mode: 'login' | 'register'): void {
    this.mode = mode;
    this.error = '';
    this.loading = false;

    if (mode === 'login') {
      this.useDemoUser();
      return;
    }

    this.username = '';
    this.email = '';
    this.password = '';
  }

  useDemoUser(): void {
    this.username = 'demo';
    this.email = 'demo@example.com';
    this.password = 'demo1234';
  }

  useDemoAdmin(): void {
    this.username = 'admin';
    this.email = 'admin@example.com';
    this.password = 'admin1234';
  }

  login(): void {
    this.loading = true;
    this.error = '';
    this.auth.login(this.username, this.password).subscribe({
      next: () => {
        this.notification.show('Logged in successfully.', 'success');
        this.router.navigateByUrl('/restaurants');
      },
      error: (error) => {
        this.error = error.message;
        this.notification.show(error.message, 'error');
        this.loading = false;
      },
    });
  }

  register(): void {
    this.loading = true;
    this.error = '';
    this.auth.register(this.username, this.email, this.password).subscribe({
      next: () => {
        this.notification.show('Account created. Welcome!', 'success');
        this.router.navigateByUrl('/restaurants');
      },
      error: (error) => {
        this.error = error.message;
        this.notification.show(error.message, 'error');
        this.loading = false;
      },
    });
  }

  submit(): void {
    if (this.mode === 'login') {
      this.login();
      return;
    }

    this.register();
  }
}
