import pandas as pd

df = pd.read_csv("morning_stock.csv")


class Ingredient:
    def __init__(self, ingredient, Qty_kg, cost_per_kg):
        self.ingredient = ingredient
        self.Qty_kg = Qty_kg
        self.cost_per_kg = cost_per_kg

    def use_item(self, amount):
        if amount <= self.Qty_kg:
            self.Qty_kg -= amount
        else:
            print(f"Not enough {self.ingredient} in stock!")


df = df.rename(columns={"ingredents": "ingredient",
                        "qty.kg": "current_quantity",
                        "cost-per-kg": "cost_per_kg"})

coffee_row = df[df["ingredient"] == "cofee beens"].iloc[0]
beans_object = Ingredient(coffee_row["ingredient"],
                          coffee_row["current_quantity"],
                          coffee_row["cost_per_kg"])
beans_object.use_item(2.5)

df.loc[df["ingredient"] == "cofee beens", "current_quantity"] = beans_object.Qty_kg
df.to_csv("evening_Stock.csv", index=False)
print(df)
