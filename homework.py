

class BMW:
    """
    Represents a BMW car with fuel and speed characteristics.
    """
    def fuel_type(self):
        """Displays the fuel type for BMW."""
        print("BMW uses Gasoline.")

    def max_speed(self):
        """Displays the maximum speed for BMW."""
        
        print("BMW max speed: 250 km/h")

class Ferrari:
    """
    Represents a Ferrari car with fuel and speed characteristics.
    """
    def fuel_type(self):
        """Displays the fuel type for Ferrari."""
        print("Ferrari uses High-Octane Gasoline.")

    def max_speed(self):
        """Displays the maximum speed for Ferrari."""
       
        print("Ferrari max speed: 340 km/h")



def car_info(car_object):
    """
    A function that takes any car object and calls its methods.
    This demonstrates polymorphism because the function doesn't care 
    *what* the object is, only that it has the required methods 
    (fuel_type and max_speed).
    """
    print("-" * 30)
   
    car_object.fuel_type()
    car_object.max_speed()
    print("-" * 30)


bmw_m3 = BMW()
ferrari_f8 = Ferrari()

print("--- Demonstrating Polymorphism with a Single Function ---")
car_info(bmw_m3)
car_info(ferrari_f8)
print("\n--- Demonstrating Polymorphism with a Loop ---")
cars = [bmw_m3, ferrari_f8]
for car in cars:
    car.fuel_type()
    car.max_speed()
    print("-" * 15)