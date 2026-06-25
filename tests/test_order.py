"""Tests for the Order model."""

import pytest
from src.models.order import Order, OrderItem, OrderStatus


class TestOrderItem:
    def test_create_valid_item(self):
        item = OrderItem(product_name="Widget", unit_price=9.99, quantity=2)
        assert item.product_name == "Widget"
        assert item.unit_price == 9.99
        assert item.quantity == 2

    def test_subtotal(self):
        item = OrderItem(product_name="Widget", unit_price=9.99, quantity=3)
        assert item.subtotal == pytest.approx(29.97)

    def test_empty_product_name_raises(self):
        with pytest.raises(ValueError, match="Product name cannot be empty"):
            OrderItem(product_name="", unit_price=5.0, quantity=1)

    def test_negative_price_raises(self):
        with pytest.raises(ValueError, match="Unit price cannot be negative"):
            OrderItem(product_name="Widget", unit_price=-1.0, quantity=1)

    def test_zero_quantity_raises(self):
        with pytest.raises(ValueError, match="Quantity must be positive"):
            OrderItem(product_name="Widget", unit_price=5.0, quantity=0)

    def test_negative_quantity_raises(self):
        with pytest.raises(ValueError, match="Quantity must be positive"):
            OrderItem(product_name="Widget", unit_price=5.0, quantity=-1)


class TestOrder:
    def test_create_order(self):
        order = Order(customer_name="Alice")
        assert order.customer_name == "Alice"
        assert order.status == OrderStatus.PENDING
        assert order.items == []
        assert order.notes is None

    def test_empty_customer_name_raises(self):
        with pytest.raises(ValueError, match="Customer name cannot be empty"):
            Order(customer_name="")

    def test_add_item(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 9.99, 2)
        assert len(order.items) == 1
        assert order.items[0].product_name == "Widget"

    def test_add_multiple_items(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 9.99, 2)
        order.add_item("Gadget", 19.99, 1)
        assert len(order.items) == 2

    def test_total(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 2)
        order.add_item("Gadget", 20.0, 1)
        assert order.total == pytest.approx(40.0)

    def test_total_empty_order(self):
        order = Order(customer_name="Alice")
        assert order.total == 0.0

    def test_item_count(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 2)
        order.add_item("Gadget", 20.0, 3)
        assert order.item_count == 5

    def test_remove_item(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 2)
        order.add_item("Gadget", 20.0, 1)
        order.remove_item("Widget")
        assert len(order.items) == 1
        assert order.items[0].product_name == "Gadget"

    def test_remove_nonexistent_item_raises(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        with pytest.raises(ValueError, match="not found"):
            order.remove_item("Nonexistent")

    def test_confirm_order(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        assert order.status == OrderStatus.CONFIRMED

    def test_confirm_empty_order_raises(self):
        order = Order(customer_name="Alice")
        with pytest.raises(ValueError, match="Cannot confirm an empty order"):
            order.confirm()

    def test_ship_order(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        order.ship()
        assert order.status == OrderStatus.SHIPPED

    def test_ship_non_confirmed_raises(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        with pytest.raises(ValueError, match="Only confirmed orders"):
            order.ship()

    def test_deliver_order(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        order.ship()
        order.deliver()
        assert order.status == OrderStatus.DELIVERED

    def test_deliver_non_shipped_raises(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        with pytest.raises(ValueError, match="Only shipped orders"):
            order.deliver()

    def test_cancel_pending_order(self):
        order = Order(customer_name="Alice")
        order.cancel()
        assert order.status == OrderStatus.CANCELLED

    def test_cancel_confirmed_order(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        order.cancel()
        assert order.status == OrderStatus.CANCELLED

    def test_cancel_delivered_raises(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        order.ship()
        order.deliver()
        with pytest.raises(ValueError, match="Cannot cancel"):
            order.cancel()

    def test_cancel_already_cancelled_raises(self):
        order = Order(customer_name="Alice")
        order.cancel()
        with pytest.raises(ValueError, match="Cannot cancel"):
            order.cancel()

    def test_add_item_to_non_pending_raises(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        with pytest.raises(ValueError, match="Cannot modify a non-pending order"):
            order.add_item("Gadget", 20.0, 1)

    def test_remove_item_from_non_pending_raises(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        with pytest.raises(ValueError, match="Cannot modify a non-pending order"):
            order.remove_item("Widget")

    def test_confirm_non_pending_raises(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        order.confirm()
        with pytest.raises(ValueError, match="Only pending orders"):
            order.confirm()

    def test_str_representation(self):
        order = Order(customer_name="Alice")
        order.add_item("Widget", 10.0, 1)
        result = str(order)
        assert "Alice" in result
        assert "1 items" in result
        assert "pending" in result

    def test_order_with_notes(self):
        order = Order(customer_name="Alice", notes="Rush delivery")
        assert order.notes == "Rush delivery"
