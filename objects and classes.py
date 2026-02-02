class vehicle:
    def __init__(self,speed,mileage):
        self.speed = speed
        self.mileage = mileage

modelx= vehicle(200,22)
modely= vehicle(240,24)

print("The model's speed = ",modelx.speed)
print("The model's mileage = ",modelx.mileage)
print("The model's speed = ",modely.speed)
print("The model's mileage = ",modely.mileage)