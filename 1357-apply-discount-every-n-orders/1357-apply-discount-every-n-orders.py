class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_factor = (100 - discount) / 100.0
        self.count = 0
        self.price_map = dict(zip(products, prices))

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        subtotal = sum(self.price_map[p] * amt for p, amt in zip(product, amount))
        
        if self.count % self.n == 0:
            return subtotal * self.discount_factor
        return float(subtotal)