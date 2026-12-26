import pytest

from shop.cart import Cart


def test_add_and_total():
    c = Cart()
    c.add("A", 10.0, 2)
    c.add("B", 5.5)
    assert c.total() == 25.5


def test_add_same_sku_merges():
    c = Cart()
    c.add("A", 10.0)
    c.add("A", 10.0, 3)
    assert c.items["A"]["qty"] == 4


def test_invalid_qty():
    with pytest.raises(ValueError):
        Cart().add("A", 1.0, 0)
