"""Product model."""

from dataclasses import dataclass, field
from typing import Optional, List


@dataclass
class Product:
    """Represents a product in the catalog."""

    name: str
    price: float
    quantity: int = 0
    description: Optional[str] = None
    tags: List[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.name:
            raise ValueError("Product name cannot be empty")
        if self.price < 0:
            raise ValueError("Price cannot be negative")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative")

    @property
    def is_in_stock(self) -> bool:
        """Check if the product is in stock."""
        return self.quantity > 0

    @property
    def total_value(self) -> float:
        """Calculate total inventory value for this product."""
        return self.price * self.quantity

    def add_stock(self, amount: int) -> None:
        """Add stock to the product.

        Raises:
            ValueError: If amount is negative.
        """
        if amount < 0:
            raise ValueError("Cannot add negative stock")
        self.quantity += amount

    def remove_stock(self, amount: int) -> None:
        """Remove stock from the product.

        Raises:
            ValueError: If amount is negative or exceeds current stock.
        """
        if amount < 0:
            raise ValueError("Cannot remove negative stock")
        if amount > self.quantity:
            raise ValueError("Insufficient stock")
        self.quantity -= amount

    def apply_discount(self, percent: float) -> float:
        """Apply a percentage discount and return the new price.

        Raises:
            ValueError: If percent is not between 0 and 100.
        """
        if percent < 0 or percent > 100:
            raise ValueError("Discount must be between 0 and 100")
        self.price = self.price * (1 - percent / 100)
        return self.price

    def add_tag(self, tag: str) -> None:
        """Add a tag to the product."""
        if tag and tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag: str) -> None:
        """Remove a tag from the product."""
        if tag in self.tags:
            self.tags.remove(tag)

    def __str__(self) -> str:
        stock_status = "in stock" if self.is_in_stock else "out of stock"
        return f"Product({self.name}, ${self.price:.2f}, {stock_status})"
