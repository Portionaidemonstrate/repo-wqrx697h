"""Order model."""

from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime
from enum import Enum


class OrderStatus(Enum):
    """Order status enumeration."""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


@dataclass
class OrderItem:
    """Represents an item in an order."""

    product_name: str
    unit_price: float
    quantity: int

    def __post_init__(self):
        if not self.product_name:
            raise ValueError("Product name cannot be empty")
        if self.unit_price < 0:
            raise ValueError("Unit price cannot be negative")
        if self.quantity <= 0:
            raise ValueError("Quantity must be positive")

    @property
    def subtotal(self) -> float:
        """Calculate the subtotal for this item."""
        return self.unit_price * self.quantity


@dataclass
class Order:
    """Represents a customer order."""

    customer_name: str
    items: List[OrderItem] = field(default_factory=list)
    status: OrderStatus = OrderStatus.PENDING
    created_at: datetime = field(default_factory=datetime.now)
    notes: Optional[str] = None

    def __post_init__(self):
        if not self.customer_name:
            raise ValueError("Customer name cannot be empty")

    @property
    def total(self) -> float:
        """Calculate the total order amount."""
        return sum(item.subtotal for item in self.items)

    @property
    def item_count(self) -> int:
        """Return the total number of items in the order."""
        return sum(item.quantity for item in self.items)

    def add_item(self, product_name: str, unit_price: float, quantity: int) -> None:
        """Add an item to the order.

        Raises:
            ValueError: If order is not in PENDING status.
        """
        if self.status != OrderStatus.PENDING:
            raise ValueError("Cannot modify a non-pending order")
        item = OrderItem(product_name=product_name, unit_price=unit_price, quantity=quantity)
        self.items.append(item)

    def remove_item(self, product_name: str) -> None:
        """Remove an item from the order by product name.

        Raises:
            ValueError: If order is not pending or item not found.
        """
        if self.status != OrderStatus.PENDING:
            raise ValueError("Cannot modify a non-pending order")
        for i, item in enumerate(self.items):
            if item.product_name == product_name:
                self.items.pop(i)
                return
        raise ValueError(f"Item '{product_name}' not found in order")

    def confirm(self) -> None:
        """Confirm the order.

        Raises:
            ValueError: If order has no items or is not pending.
        """
        if self.status != OrderStatus.PENDING:
            raise ValueError("Only pending orders can be confirmed")
        if not self.items:
            raise ValueError("Cannot confirm an empty order")
        self.status = OrderStatus.CONFIRMED

    def ship(self) -> None:
        """Mark the order as shipped.

        Raises:
            ValueError: If order is not confirmed.
        """
        if self.status != OrderStatus.CONFIRMED:
            raise ValueError("Only confirmed orders can be shipped")
        self.status = OrderStatus.SHIPPED

    def deliver(self) -> None:
        """Mark the order as delivered.

        Raises:
            ValueError: If order is not shipped.
        """
        if self.status != OrderStatus.SHIPPED:
            raise ValueError("Only shipped orders can be delivered")
        self.status = OrderStatus.DELIVERED

    def cancel(self) -> None:
        """Cancel the order.

        Raises:
            ValueError: If order is already delivered or cancelled.
        """
        if self.status in (OrderStatus.DELIVERED, OrderStatus.CANCELLED):
            raise ValueError("Cannot cancel a delivered or already cancelled order")
        self.status = OrderStatus.CANCELLED

    def __str__(self) -> str:
        return f"Order({self.customer_name}, {len(self.items)} items, {self.status.value})"
