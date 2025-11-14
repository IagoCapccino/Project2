class Beverage:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

class VendingMachine:
    def __init__(self, beverages):
        self.beverages = beverages
        self.on =  True

    def ItemSelect(self):
        while self.on:
            for i in self.beverages:
                print(f"{i.brand}, ${i.price}")
            UserDrink = input("Select a beverage: ")
            UserBeverage = ""
            for i in self.beverages:
                if i.brand.lower() == UserDrink.lower():
                    UserBeverage = i
            UserMoney = float(input("Add money to the machine: $"))
            while UserMoney <= UserBeverage.price:
                UserMoney = float(input("Add more money to the machine: $"))
            print()
            print(f"Here's your {UserBeverage.brand}!")
            print()


Drink1 = Beverage("Water", 1.99)
Drink2 = Beverage("Fanta", 3.99)
Drink3 = Beverage("Sprite", 3.50)
Drink4 = Beverage("Pepsi", 4.50)
Drink5 = Beverage("Dr Pepper", 2.99)
Drink6 = Beverage("RedBull", 5.50)

Beverages = [Drink1, Drink2, Drink3, Drink4, Drink5, Drink6]

SodaMachine = VendingMachine(Beverages)
SodaMachine.ItemSelect()