import { Routes } from '@angular/router';
import { CartPage } from './pages/cart/cart';
import { HistoryPage } from './pages/history/history';
import { LoginPage } from './pages/login/login';
import { RestaurantsPage } from './pages/restaurants/restaurants';
import { authGuard, guestGuard } from './core/auth.guard';

export const routes: Routes = [
  { path: 'login', component: LoginPage, canActivate: [guestGuard] },
  { path: 'restaurants', component: RestaurantsPage, canActivate: [authGuard] },
  { path: 'cart', component: CartPage, canActivate: [authGuard] },
  { path: 'history', component: HistoryPage, canActivate: [authGuard] },
  { path: '', redirectTo: 'login', pathMatch: 'full' },
  { path: '**', redirectTo: 'login' },
];
