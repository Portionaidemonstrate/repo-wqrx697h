"""Tests for the Product model."""

import pytest
from src.models.product import Product


class TestProduct:
    def test_create_product(self):
        p = Product(name="Widget", price=9.99)
        assert p.name == "Widget"
        assert p.price == 9.99
        assert p.quantity == 0
        assert p.description is None
        assert p.tags == []

    def test_create_product_with_all_fields(self):
        p = Product(name="Widget", price=9.99, quantity=10, description="A nice widget", tags=["sale"])
        assert p.quantity == 10
        assert p.description == "A nice widget"
        assert p.tags == ["sale"]

    def test_empty_name_raises(self):
        with pytest.raises(ValueError, match="Product name cannot be empty"):
            Product(name="", price=9.99)

    def test_negative_price_raises(self):
        with pytest.raises(ValueError, match="Price cannot be negative"):
            Product(name="Widget", price=-1.0)

    def test_negative_quantity_raises(self):
        with pytest.raises(ValueError, match="Quantity cannot be negative"):
            Product(name="Widget", price=9.99, quantity=-1)

    def test_is_in_stock_true(self):
        p = Product(name="Widget", price=9.99, quantity=5)
        assert p.is_in_stock is True

    def test_is_in_stock_false(self):
        p = Product(name="Widget", price=9.99, quantity=0)
        assert p.is_in_stock is False

    def test_total_value(self):
        p = Product(name="Widget", price=10.0, quantity=5)
        assert p.total_value == pytest.approx(50.0)

    def test_add_stock(self):
        p = Product(name="Widget", price=9.99, quantity=5)
        p.add_stock(3)
        assert p.quantity == 8

    def test_add_stock_negative_raises(self):
        p = Product(name="Widget", price=9.99, quantity=5)
        with pytest.raises(ValueError, match="Cannot add negative stock"):
            p.add_stock(-1)

    def test_remove_stock(self):
        p = Product(name="Widget", price=9.99, quantity=5)
        p.remove_stock(3)
        assert p.quantity == 2

    def test_remove_stock_negative_raises(self):
        p = Product(name="Widget", price=9.99, quantity=5)
        with pytest.raises(ValueError, match="Cannot remove negative stock"):
            p.remove_stock(-1)

    def test_remove_stock_insufficient_raises(self):
        p = Product(name="Widget", price=9.99, quantity=5)
        with pytest.raises(ValueError, match="Insufficient stock"):
            p.remove_stock(10)

    def test_apply_discount(self):
        p = Product(name="Widget", price=100.0, quantity=1)
        new_price = p.apply_discount(25)
        assert new_price == pytest.approx(75.0)
        assert p.price == pytest.approx(75.0)

    def test_apply_discount_zero(self):
        p = Product(name="Widget", price=100.0, quantity=1)
        new_price = p.apply_discount(0)
        assert new_price == pytest.approx(100.0)

    def test_apply_discount_100(self):
        p = Product(name="Widget", price=100.0, quantity=1)
        new_price = p.apply_discount(100)
        assert new_price == pytest.approx(0.0)

    def test_apply_discount_invalid_raises(self):
        p = Product(name="Widget", price=100.0, quantity=1)
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            p.apply_discount(-10)
        with pytest.raises(ValueError, match="Discount must be between 0 and 100"):
            p.apply_discount(110)

    def test_add_tag(self):
        p = Product(name="Widget", price=9.99)
        p.add_tag("electronics")
        assert "electronics" in p.tags

    def test_add_tag_duplicate_ignored(self):
        p = Product(name="Widget", price=9.99)
        p.add_tag("electronics")
        p.add_tag("electronics")
        assert len(p.tags) == 1

    def test_add_empty_tag_ignored(self):
        p = Product(name="Widget", price=9.99)
        p.add_tag("")
        assert p.tags == []

    def test_remove_tag(self):
        p = Product(name="Widget", price=9.99, tags=["electronics", "sale"])
        p.remove_tag("sale")
        assert "sale" not in p.tags
        assert "electronics" in p.tags

    def test_remove_nonexistent_tag(self):
        p = Product(name="Widget", price=9.99, tags=["electronics"])
        p.remove_tag("nonexistent")
        assert p.tags == ["electronics"]

    def test_str_in_stock(self):
        p = Product(name="Widget", price=9.99, quantity=5)
        result = str(p)
        assert "Widget" in result
        assert "$9.99" in result
        assert "in stock" in result

    def test_str_out_of_stock(self):
        p = Product(name="Widget", price=9.99, quantity=0)
        result = str(p)
        assert "out of stock" in result
