import { AsyncPipe, CurrencyPipe } from '@angular/common';
import { Component, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router, RouterLink } from '@angular/router';
import { CartService } from '../../core/cart.service';
import { FoodService } from '../../core/food.service';
import { CartItem, PromoPreview } from '../../core/models';
import { NotificationService } from '../../core/notification.service';

@Component({
  selector: 'app-cart-page',
  standalone: true,
  imports: [AsyncPipe, CurrencyPipe, FormsModule, RouterLink],
  templateUrl: './cart.html',
  styleUrl: './cart.css',
})
export class CartPage {
  private cart = inject(CartService);
  private foodService = inject(FoodService);
  private notification = inject(NotificationService);
  private router = inject(Router);

  items$ = this.cart.items$;
  promoCode$ = this.cart.promoCode$;
  deliveryAddress = 'KBTU, Tole Bi 59';
  paymentMethod = 'cash';
  checkoutOpen = false;
  promoCode = '';
  promoPreview: PromoPreview | null = null;
  error = '';
  success = '';

  total(items: CartItem[]): number {
    return items.reduce((sum, item) => sum + Number(item.food.price) * item.quantity, 0);
  }

  changeQuantity(foodId: number, event: Event): void {
    const input = event.target as HTMLInputElement;
    this.cart.changeQuantity(foodId, Number(input.value));
    this.notification.show('Cart quantity updated.', 'info');
  }

  clearCart(): void {
    this.cart.clear();
    this.promoPreview = null;
    this.success = 'Cart cleared.';
    this.notification.show('Cart cleared.', 'info');
  }

  openCheckout(items: CartItem[]): void {
    this.error = '';
    this.success = '';
    this.checkoutOpen = true;
    this.promoCode = this.cart.snapshot().promoCode;
    this.notification.show('Checkout opened.', 'info');
    if (this.promoCode) {
      this.validatePromo(items);
    }
  }

  closeCheckout(): void {
    this.checkoutOpen = false;
  }

  validatePromo(items: CartItem[]): void {
    const code = this.promoCode.trim().toUpperCase();
    this.promoPreview = null;
    this.cart.applyPromo(code);

    if (!code) {
      return;
    }

    this.foodService.validatePromo(code, this.total(items)).subscribe({
      next: (preview) => {
        this.promoPreview = preview;
        this.notification.show(`Promo ${preview.code} applied.`, 'success');
      },
      error: (error) => {
        this.error = error.message;
        this.notification.show(error.message, 'error');
      },
    });
  }

  payable(items: CartItem[]): number {
    return Math.max(0, this.total(items) - Number(this.promoPreview?.discount_amount || 0));
  }

  placeOrder(): void {
    const snapshot = this.cart.snapshot();
    this.error = '';
    this.success = '';

    if (!snapshot.restaurantId || !snapshot.items.length) {
      this.error = 'Cart is empty.';
      return;
    }

    this.foodService.createOrder({
      restaurant: snapshot.restaurantId,
      delivery_address: this.deliveryAddress,
      payment_method: this.paymentMethod,
      promo_code: this.promoCode.trim().toUpperCase(),
      items: snapshot.items.map((item) => ({
        food_item_id: item.food.id,
        quantity: item.quantity,
      })),
    }).subscribe({
      next: (order) => {
        this.cart.clear();
        this.checkoutOpen = false;
        this.promoPreview = null;
        this.success = `Order #${order.id} placed successfully.`;
        this.notification.show(`Order #${order.id} placed. Opening history.`, 'success');
        this.router.navigateByUrl('/history');
      },
      error: (error) => {
        this.error = error.message;
        this.notification.show(error.message, 'error');
      },
    });
  }
}
