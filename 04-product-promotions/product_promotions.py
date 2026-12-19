import pandas as pd

df = pd.read_csv("products.csv")
df = df.rename(columns={"product-id": "product_id"})


class Product:
    def __init__(self, product_id, category, price):
        self.prod_id = product_id
        self.category = category
        self.price = float(price)

    def apply_discount(self, percent_off):
        discount_amount = self.price * (percent_off / 100)
        self.price -= discount_amount
        return self.price


electronics_df = df[df["category"] == "electronics"].copy()

discounted_price = []

for i, r in electronics_df.iterrows():
    item = Product(r["product_id"], r["category"], r["price"])

    new_price = item.apply_discount(20)

    discounted_price.append(new_price)

electronics_df["discounted_price"] = discounted_price
electronics_df["Promo_Active"] = "Yes"
electronics_df.to_excel("holiday_promos.xlsx", index=False)
print(electronics_df)
