export interface User {
  id: number;
  username: string;
  email: string;
  is_admin: boolean;
}

export interface AuthResponse {
  access: string;
  user: User;
}

export interface FoodItem {
  id: number;
  restaurant: number;
  name: string;
  description: string;
  image_url: string;
  price: string;
  is_available: boolean;
}

export interface Restaurant {
  id: number;
  owner_username: string;
  name: string;
  category: string;
  address: string;
  description: string;
  image_url: string;
  rating: string;
  is_active: boolean;
  created_at: string;
  foods: FoodItem[];
}

export interface CartItem {
  food: FoodItem;
  quantity: number;
}

export interface OrderItem {
  id: number;
  food_item: number;
  food_name: string;
  quantity: number;
  price: string;
}

export interface Order {
  id: number;
  username: string;
  restaurant: number;
  restaurant_name: string;
  status: string;
  delivery_address: string;
  payment_method: string;
  promo_code: string;
  subtotal_price: string;
  discount_amount: string;
  total_price: string;
  created_at: string;
  items: OrderItem[];
}

export interface PromoPreview {
  code: string;
  description: string;
  discount_percent: number;
  discount_amount: string;
}
