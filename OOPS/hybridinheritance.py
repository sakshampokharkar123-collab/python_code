class Vehicle:
    def vehicle_info(self):
        print("Inside Vehicle class")

class Car(Vehicle):
    def car_info(self):   
        print("Inside Car class")

class Truck(vehicle):
    def truck_info(self):
        print("Inside Car class")             

class SportsCar(Car, Vehicle):
    def sports_car_info(self):
        print("Inside SportsCar class")        

s_car = SportsCar()

s_car.vehicle_info()

