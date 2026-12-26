"""示例业务代码: 一个简单的购物车, 作为评审实践的被修改对象。"""


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, sku, price, qty=1):
        if qty <= 0:
            raise ValueError("qty must be positive")
        if sku in self.items:
            self.items[sku]["qty"] += qty
        else:
            self.items[sku] = {"price": price, "qty": qty}

    def remove(self, sku):
        self.items.pop(sku, None)

    def update_qty(self, sku, qty):
        """修改商品数量, 数量为0时删除该商品"""
        if qty < 0:
            raise ValueError("qty must not be negative")
        self.items[sku]["qty"] = qty

    def total(self):
        return round(sum(i["price"] * i["qty"] for i in self.items.values()), 2)
