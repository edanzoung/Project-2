from pathlib import Path
import os

class VendingMachine:
    def __init__(self, items_folder):
        self.balance = 0.0
        self.selected = None
        self.products = {}

        for file in os.listdir(items_folder):
            #print(file)
            if file.endswith(".png"):
                name = file[:-4].title()

                self.products[name] = {
                    "image": Path(items_folder) / file,
                    "price": 1.50,
                    "stock": 5
                }

    def add_money(self, amount):
        self.balance = round(self.balance + amount, 2)
        
    def return_money(self):
        amount = self.balance
        self.balance = 0.0
        return amount

    def buy(self):
        if self.selected not in self.products:
            return "Please select an item."

        product = self.products[self.selected]
        if product["stock"] <= 0:
            return "This item is out of stock."
        if self.balance < product["price"]:
            return "Not enough money."

        self.balance = round(self.balance - product["price"], 2)
        product["stock"] -= 1
        item_bought = self.selected
        self.selected = None
        return f"Enjoy your {item_bought}!"

    
