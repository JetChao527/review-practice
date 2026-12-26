from shop.cart import Cart


def test_count():
    c = Cart()
    c.add("A", 10.0, 2)
    c.add("B", 5.0, 3)
    assert c.count() == 5


def test_clear():
    c = Cart()
    c.add("A", 10.0)
    c.clear()
    assert c.count() == 0
    assert c.total() == 0
