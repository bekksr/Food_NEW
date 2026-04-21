import { CommonModule, DatePipe } from '@angular/common';
import { Component, OnDestroy, OnInit, inject } from '@angular/core';
import { FoodService } from '../../core/food.service';
import { Order } from '../../core/models';
import { NotificationService } from '../../core/notification.service';

@Component({
  selector: 'app-history-page',
  standalone: true,
  imports: [CommonModule, DatePipe],
  templateUrl: './history.html',
  styleUrl: './history.css',
})
export class HistoryPage implements OnInit, OnDestroy {
  private notification = inject(NotificationService);

  orders: Order[] = [];
  selectedOrder: Order | null = null;
  error = '';
  loading = false;
  now = Date.now();
  private timer = window.setInterval(() => (this.now = Date.now()), 1000);

  constructor(private foodService: FoodService) {}

  ngOnInit(): void {
    this.loadOrders();
  }

  ngOnDestroy(): void {
    window.clearInterval(this.timer);
  }

  loadOrders(): void {
    this.loading = true;
    this.error = '';
    this.foodService.getOrders().subscribe({
      next: (orders) => {
        this.orders = orders;
        this.loading = false;
        this.notification.show('Order history refreshed.', 'info');
      },
      error: (error) => {
        this.error = error.message;
        this.loading = false;
        this.notification.show(error.message, 'error');
      },
    });
  }

  cancelOrder(id: number): void {
    this.foodService.cancelOrder(id).subscribe({
      next: (updated) => {
        this.orders = this.orders.map((order) => (order.id === id ? updated : order));
        if (this.selectedOrder?.id === id) {
          this.selectedOrder = updated;
        }
        this.notification.show(`Order #${id} cancelled.`, 'info');
      },
      error: (error) => {
        this.error = error.message;
        this.notification.show(error.message, 'error');
      },
    });
  }

  openOrder(order: Order): void {
    this.selectedOrder = order;
    this.notification.show(`Order #${order.id} details opened.`, 'info');
  }

  closeOrder(): void {
    this.selectedOrder = null;
  }

  elapsedMinutes(order: Order): number {
    return Math.max(0, Math.floor((this.now - new Date(order.created_at).getTime()) / 60000));
  }

  remainingMinutes(order: Order): number {
    if (order.status === 'cancelled') {
      return 0;
    }
    return Math.max(0, 30 - this.elapsedMinutes(order));
  }

  progress(order: Order): number {
    if (order.status === 'cancelled') {
      return 100;
    }
    return Math.min(100, Math.round((this.elapsedMinutes(order) / 30) * 100));
  }

  deliveryStage(order: Order): string {
    if (order.status === 'cancelled') {
      return 'Cancelled';
    }

    const elapsed = this.elapsedMinutes(order);
    if (elapsed < 5) {
      return 'Restaurant accepted the order';
    }
    if (elapsed < 18) {
      return 'Kitchen is preparing the food';
    }
    if (elapsed < 30) {
      return 'Courier is on the way';
    }
    return 'Delivered';
  }
}
