class CarRentalSystem:
    def __init__(self,Stock):
        self.Stock = Stock
    def display(self):
        print(f"Car Rental System in {self.Stock} Car is available.")
    def Rentcar(self,Quantity):
        if 0 >= Quantity:
            if 0 == Quantity:
                print("Enter a value Greatar then zero for Rent a Car.")
            else:
                print("Enter a Positev value for Rent a Car.")
        elif self.Stock < Quantity:
            print(f"Enter a Value less than Stock.")
        else:
            self.Stock = self.Stock - Quantity
            print(f"Total Price for Rent {Quantity} Car is {Quantity*1000}")
            print(f"Car Rent System in Total Car Remaining in Stock is {self.Stock}.")

print("Welcome to Car Rental System")

while True:
    a = CarRentalSystem(100)

    usre = '''
Press the Number 1 for check Total cars available in Car rental System.
Press Number 2 for Rent a car.
Press Number 3 to Exit.
'''
    user = int(input(usre))
    if user == 1:
        a.display()
    elif user == 2:
        R = int(input("Enter a Quantity for Rent a Car :"))
        a.Rentcar(R)
    else:
        if user == 3:
            break
        else:
            print("Invalid input. Please try again.")