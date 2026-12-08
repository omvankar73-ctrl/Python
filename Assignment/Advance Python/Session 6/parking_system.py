# Base class
class Vehicle:
    def __init__(self, reg_no, owner, hours, rate):
        self.reg_no = reg_no
        self.owner = owner
        self.hours = hours
        self.rate = rate
    def parking_charge(self):
        return self.hours * self.rate
# Child class: Two Wheeler
class TwoWheeler(Vehicle):
    def __init__(self, reg_no, owner, hours):
        super().__init__(reg_no, owner, hours, 10)
# Child class: Four Wheeler
class FourWheeler(Vehicle):
    def __init__(self, reg_no, owner, hours):
        super().__init__(reg_no, owner, hours, 30)
# Multilevel inheritance
class ElectricCar(FourWheeler):
    def __init__(self, reg_no, owner, hours, battery_kwh):
        super().__init__(reg_no, owner, hours)
        self.battery_kwh = battery_kwh

    def charging_cost(self, units):
        return units * 12
# Plain class for valet service
class ValetService:
    def valet_fee(self):
        return 50
# Multiple inheritance
class ValetElectricCar(ElectricCar, ValetService):
    def __init__(self, reg_no, owner, hours, battery_kwh):
        ElectricCar.__init__(
            self, reg_no, owner, hours, battery_kwh
        )

    def bill(self, units):
        return (
            self.parking_charge()
            + self.charging_cost(units)
            + self.valet_fee()
        )
# Task 1 Testing
print("===== TASK 1: PARKING CHARGES =====")
car = FourWheeler("GJ01AB1234", "Rahul", 3)
bike = TwoWheeler("GJ01CD5678", "Amit", 5)
print("Four Wheeler Charge: ₹", car.parking_charge())
print("Two Wheeler Charge: ₹", bike.parking_charge())
# Task 2 Testing
print("\n===== TASK 2: ELECTRIC CAR =====")
electric_car = ElectricCar("GJ01EF1111", "Raj", 2, 50)
print("Parking Charge: ₹", electric_car.parking_charge())
print("Charging Cost: ₹", electric_car.charging_cost(10))
# Task 3 Testing
print("\n===== TASK 3: VALET ELECTRIC CAR =====")
valet_car = ValetElectricCar("GJ01GH2222", "Jay", 2, 60)
print("Total Bill: ₹", valet_car.bill(10))
# Task 4: Day-End Report
print("\n===== DAY END PARKING REPORT =====")
vehicles = [
    TwoWheeler("GJ01AA1001", "Aman", 2),
    TwoWheeler("GJ01AA1002", "Karan", 4),
    FourWheeler("GJ01BB1003", "Ravi", 3),
    FourWheeler("GJ01BB1004", "Mehul", 5),
    ElectricCar("GJ01CC1005", "Raj", 2, 50),
    ElectricCar("GJ01CC1006", "Jay", 4, 60),
    ValetElectricCar("GJ01DD1007", "Om", 2, 70),
    ValetElectricCar("GJ01DD1008", "Dev", 3, 80)
]
total_revenue = 0
for vehicle in vehicles:
    print("\nClass Name:", type(vehicle).__name__)
    print("Registration Number:", vehicle.reg_no)
    print("Parking Charge: ₹", vehicle.parking_charge())
    total_revenue += vehicle.parking_charge()
print("\n================================")
print("Total Parking Revenue: ₹", total_revenue)
print("================================")
