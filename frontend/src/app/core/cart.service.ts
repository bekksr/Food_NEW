import { Injectable } from '@angular/core';
import { BehaviorSubject, map } from 'rxjs';
import { CartItem, FoodItem } from './models';

@Injectable({ providedIn: 'root' })
export class CartService {
  private items = new BehaviorSubject<CartItem[]>([]);
  private restaurantId = new BehaviorSubject<number | null>(null);
  private promoCode = new BehaviorSubject<string>('');

  items$ = this.items.asObservable();
  restaurantId$ = this.restaurantId.asObservable();
  promoCode$ = this.promoCode.asObservable();
  count$ = this.items$.pipe(map((items) => items.reduce((total, item) => total + item.quantity, 0)));

  add(food: FoodItem, restaurantId: number): void {
    const currentRestaurant = this.restaurantId.value;
    const currentItems = currentRestaurant && currentRestaurant !== restaurantId ? [] : [...this.items.value];
    const existing = currentItems.find((item) => item.food.id === food.id);

    if (existing) {
      existing.quantity += 1;
    } else {
      currentItems.push({ food, quantity: 1 });
    }

    this.restaurantId.next(restaurantId);
    this.items.next(currentItems);
  }

  changeQuantity(foodId: number, quantity: number): void {
    const nextItems = this.items.value
      .map((item) => (item.food.id === foodId ? { ...item, quantity } : item))
      .filter((item) => item.quantity > 0);
    this.items.next(nextItems);
    if (!nextItems.length) {
      this.restaurantId.next(null);
    }
  }

  clear(): void {
    this.restaurantId.next(null);
    this.items.next([]);
    this.promoCode.next('');
  }

  applyPromo(code: string): void {
    this.promoCode.next(code.trim().toUpperCase());
  }

  removePromo(): void {
    this.promoCode.next('');
  }

  snapshot(): { restaurantId: number | null; items: CartItem[]; promoCode: string } {
    return {
      restaurantId: this.restaurantId.value,
      items: this.items.value,
      promoCode: this.promoCode.value,
    };
  }
}
