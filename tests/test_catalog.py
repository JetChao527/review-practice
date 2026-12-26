from shop.catalog import find


def test_find():
    assert find("P0001")["name"] == "商品1"
    assert find("X") is None
