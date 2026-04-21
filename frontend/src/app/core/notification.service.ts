import { Injectable } from '@angular/core';
import { BehaviorSubject } from 'rxjs';

export interface AppNotification {
  message: string;
  type: 'success' | 'error' | 'info';
}

@Injectable({ providedIn: 'root' })
export class NotificationService {
  private notification = new BehaviorSubject<AppNotification | null>(null);
  notification$ = this.notification.asObservable();
  private timer?: number;

  show(message: string, type: AppNotification['type'] = 'info'): void {
    this.notification.next({ message, type });
    window.clearTimeout(this.timer);
    this.timer = window.setTimeout(() => this.notification.next(null), 3200);
  }
}
