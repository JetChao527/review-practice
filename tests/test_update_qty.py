from shop.cart import Cart


def test_update_qty():
    c = Cart()
    c.add("A", 10.0, 2)
    c.update_qty("A", 5)
    assert c.items["A"]["qty"] == 5


def test_update_qty_zero_removes_item():
    c = Cart()
    c.add("A", 10.0, 2)
    c.update_qty("A", 0)
    assert "A" not in c.items
