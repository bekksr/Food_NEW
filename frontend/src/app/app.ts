import { AsyncPipe } from '@angular/common';
import { Component, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink, RouterLinkActive, RouterOutlet } from '@angular/router';
import { AuthService } from './core/auth.service';
import { CartService } from './core/cart.service';
import { NotificationService } from './core/notification.service';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [AsyncPipe, FormsModule, RouterLink, RouterLinkActive, RouterOutlet],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  private auth = inject(AuthService);
  private cart = inject(CartService);
  private notificationService = inject(NotificationService);
  private router = inject(Router);

  isLoggedIn$ = this.auth.isLoggedIn$;
  currentUser$ = this.auth.currentUser$;
  cartCount$ = this.cart.count$;
  notification$ = this.notificationService.notification$;
  navbarPromo = '';

  applyNavbarPromo(): void {
    this.cart.applyPromo(this.navbarPromo);
    const code = this.navbarPromo.trim().toUpperCase();
    this.notificationService.show(code ? `Promo ${code} saved for checkout.` : 'Promo removed.', 'info');
  }

  logout(): void {
    this.auth.logout().subscribe({
      complete: () => {
        this.notificationService.show('Logged out successfully.', 'info');
        this.router.navigateByUrl('/login');
      },
    });
  }
}
