import { HttpClient, HttpParams } from '@angular/common/http';
import { Injectable } from '@angular/core';
import { Observable, catchError, throwError } from 'rxjs';
import { FoodItem, Order, PromoPreview, Restaurant } from './models';

@Injectable({ providedIn: 'root' })
export class FoodService {
  private apiUrl = 'http://127.0.0.1:8000/api';

  constructor(private http: HttpClient) {}

  getRestaurants(search = ''): Observable<Restaurant[]> {
    const params = search ? new HttpParams().set('search', search) : undefined;
    return this.http.get<Restaurant[]>(`${this.apiUrl}/restaurants/`, { params }).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  createRestaurant(data: Pick<Restaurant, 'name' | 'category' | 'address' | 'description' | 'image_url'>): Observable<Restaurant> {
    return this.http.post<Restaurant>(`${this.apiUrl}/restaurants/`, data).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  deleteRestaurant(id: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}/restaurants/${id}/`).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  getFoods(restaurantId: number): Observable<FoodItem[]> {
    return this.http.get<FoodItem[]>(`${this.apiUrl}/restaurants/${restaurantId}/foods/`).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  createFood(restaurantId: number, data: { name: string; description: string; image_url: string; price: string }): Observable<FoodItem> {
    return this.http.post<FoodItem>(`${this.apiUrl}/restaurants/${restaurantId}/foods/`, data).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  createOrder(data: {
    restaurant: number;
    delivery_address: string;
    payment_method: string;
    promo_code: string;
    items: Array<{ food_item_id: number; quantity: number }>;
  }): Observable<Order> {
    return this.http.post<Order>(`${this.apiUrl}/orders/`, data).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  getOrders(): Observable<Order[]> {
    return this.http.get<Order[]>(`${this.apiUrl}/orders/`).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  cancelOrder(id: number): Observable<Order> {
    return this.http.delete<Order>(`${this.apiUrl}/orders/${id}/`).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  validatePromo(code: string, subtotal: number): Observable<PromoPreview> {
    return this.http.post<PromoPreview>(`${this.apiUrl}/promos/validate/`, { code, subtotal }).pipe(
      catchError((error) => this.handleError(error)),
    );
  }

  private handleError(error: any) {
    const detail = error?.error?.detail || error?.error?.non_field_errors?.[0] || 'API request failed.';
    return throwError(() => new Error(detail));
  }
}
