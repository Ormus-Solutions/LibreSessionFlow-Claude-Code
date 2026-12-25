// Invented module for the outline tests.
export function addItem(cart: string[], item: string) {
  cart.push(item);
  return cart;
}

const double = (n: number) => n * 2;

class Cart {
  constructor() {
    this.items = [];
  }

  total() {
    return this.items.length;
  }
}

interface Price {
  amount: number;
}
