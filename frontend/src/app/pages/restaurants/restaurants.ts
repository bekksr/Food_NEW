import { CommonModule } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { AuthService } from '../../core/auth.service';
import { CartService } from '../../core/cart.service';
import { FoodService } from '../../core/food.service';
import { FoodItem, Restaurant } from '../../core/models';
import { NotificationService } from '../../core/notification.service';

@Component({
  selector: 'app-restaurants-page',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './restaurants.html',
  styleUrl: './restaurants.css',
})
export class RestaurantsPage implements OnInit {
  private auth = inject(AuthService);
  private foodService = inject(FoodService);
  private cart = inject(CartService);
  private notification = inject(NotificationService);

  restaurants: Restaurant[] = [];
  foods: FoodItem[] = [];
  searchResults: Array<{ food: FoodItem; restaurant: Restaurant }> = [];
  selectedRestaurant: Restaurant | null = null;
  search = '';
  error = '';
  success = '';
  loading = false;
  isAdmin$ = this.auth.isAdmin$;
  promoCode = '';

  newRestaurant = {
    name: '',
    category: '',
    address: '',
    description: '',
    image_url: '',
  };

  newFood = {
    name: '',
    description: '',
    image_url: '',
    price: '',
  };

  ngOnInit(): void {
    this.loadRestaurants();
  }

  loadRestaurants(): void {
    this.loading = true;
    this.error = '';
    this.foodService.getRestaurants(this.search).subscribe({
      next: (restaurants) => {
        this.restaurants = restaurants;
        this.searchResults = this.buildFoodSearchResults(restaurants);
        this.loading = false;
        this.notification.show(
          this.search ? `Found ${restaurants.length} restaurants and ${this.searchResults.length} dishes.` : 'Restaurants refreshed.',
          'info',
        );
      },
      error: (error) => this.showError(error.message),
    });
  }

  createRestaurant(): void {
    this.error = '';
    this.foodService.createRestaurant(this.newRestaurant).subscribe({
      next: (restaurant) => {
        this.restaurants = [restaurant, ...this.restaurants];
        this.newRestaurant = { name: '', category: '', address: '', description: '', image_url: '' };
        this.success = 'Restaurant created.';
        this.notification.show('Restaurant created.', 'success');
      },
      error: (error) => this.showError(error.message),
    });
  }

  deleteRestaurant(id: number): void {
    this.foodService.deleteRestaurant(id).subscribe({
      next: () => {
        this.restaurants = this.restaurants.filter((restaurant) => restaurant.id !== id);
        if (this.selectedRestaurant?.id === id) {
          this.selectedRestaurant = null;
          this.foods = [];
        }
        this.notification.show('Restaurant deleted.', 'info');
      },
      error: (error) => this.showError(error.message),
    });
  }

  selectRestaurant(restaurant: Restaurant): void {
    this.selectedRestaurant = restaurant;
    this.success = '';
    this.foodService.getFoods(restaurant.id).subscribe({
      next: (foods) => {
        this.foods = foods;
        this.notification.show(`${restaurant.name} menu opened.`, 'info');
      },
      error: (error) => this.showError(error.message),
    });
  }

  createFood(): void {
    if (!this.selectedRestaurant) {
      this.showError('Select a restaurant first.');
      return;
    }

    this.foodService.createFood(this.selectedRestaurant.id, this.newFood).subscribe({
      next: (food) => {
        this.foods = [food, ...this.foods];
        this.newFood = { name: '', description: '', image_url: '', price: '' };
        this.success = 'Food item added.';
        this.notification.show('Food item added.', 'success');
      },
      error: (error) => this.showError(error.message),
    });
  }

  addToCart(food: FoodItem): void {
    if (this.selectedRestaurant) {
      this.cart.add(food, this.selectedRestaurant.id);
      this.success = `${food.name} added to cart.`;
      this.notification.show(`${food.name} added to cart.`, 'success');
    }
  }

  addSearchResultToCart(food: FoodItem, restaurant: Restaurant): void {
    this.cart.add(food, restaurant.id);
    this.success = `${food.name} from ${restaurant.name} added to cart.`;
    this.notification.show(`${food.name} added to cart.`, 'success');
  }

  applyPromo(): void {
    this.cart.applyPromo(this.promoCode);
    this.success = this.promoCode
      ? `Promo ${this.promoCode.toUpperCase()} saved. It will be checked at checkout.`
      : 'Promo removed.';
    this.notification.show(this.success, 'info');
  }

  private showError(message: string): void {
    this.error = message;
    this.loading = false;
    this.notification.show(message, 'error');
  }

  private buildFoodSearchResults(restaurants: Restaurant[]): Array<{ food: FoodItem; restaurant: Restaurant }> {
    const query = this.search.trim().toLowerCase();
    if (!query) {
      return [];
    }

    return restaurants.flatMap((restaurant) =>
      restaurant.foods
        .filter((food) =>
          [food.name, food.description, restaurant.name, restaurant.category].some((value) =>
            value.toLowerCase().includes(query),
          ),
        )
        .map((food) => ({ food, restaurant })),
    );
  }
}
