# M15P2 - Car class and a derived Sportcar class with options
class Car:
    def __init__(self, make, model, sticker_price):
        self.car_make = make
        self.car_model = model
        self.car_sticker_price = sticker_price

    def make(self):
        return self.car_make

    def model(self):
        return self.car_model

    def sticker_price(self):
        return self.car_sticker_price

    def discount_price(self):
        return self.car_sticker_price * 0.90


class Sportcar(Car):
    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self.wheels = "N"
        self.engine = "N"
        self.interior = "N"

    def sport_wheels(self, choice):
        self.wheels = choice.upper()

    def sport_engine(self, choice):
        self.engine = choice.upper()

    def sport_interior(self, choice):
        self.interior = choice.upper()

    def updated_price(self):
        price = self.discount_price()
        if self.wheels == "Y":
            price = price + 1000.00
        if self.engine == "Y":
            price = price + 3000.00
        if self.interior == "Y":
            price = price + 2000.00
        return price


cars = [Car("Honda", "Accord", 30000.00),
        Car("Toyota", "Camry", 28000.00)]

print("Cars")
print(f"{'Make':<10}{'Model':<12}{'Sticker':>12}{'Discount':>12}")
for car in cars:
    print(f"{car.make():<10}{car.model():<12}{car.sticker_price():>12,.2f}"
          f"{car.discount_price():>12,.2f}")

sport_1 = Sportcar("Ford", "Mustang", 45000.00)
sport_2 = Sportcar("Chevrolet", "Corvette", 70000.00)

combinations = [("N", "N", "N"), ("Y", "N", "N"), ("N", "Y", "N"), ("N", "N", "Y"),
                ("Y", "Y", "N"), ("Y", "N", "Y"), ("N", "Y", "Y"), ("Y", "Y", "Y")]

for sport in [sport_1, sport_2]:
    print()
    print(f"Sportcar: {sport.make()} {sport.model()}   Sticker: ${sport.sticker_price():,.2f}"
          f"   Discount: ${sport.discount_price():,.2f}")
    print(f"{'Wheels':<8}{'Engine':<8}{'Interior':<10}{'Updated Price':>15}")
    for wheels, engine, interior in combinations:
        sport.sport_wheels(wheels)
        sport.sport_engine(engine)
        sport.sport_interior(interior)
        print(f"{wheels:<8}{engine:<8}{interior:<10}{sport.updated_price():>15,.2f}")
