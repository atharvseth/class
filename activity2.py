class car :
    car_name = "mahindra XUV700"
    def __init__(self, max_speed, mileage):
        self.max_speed = max_speed
        self.mileage = mileage

model1x = car(240, 18)
print("car name is", model1x.car_name)
print("max speed is", model1x.max_speed)
print("mileage is", model1x.mileage)

