class parrots:
    species= "birds" 

    def __init__(self, name, age):
        self.name=name
        self.age=age

blu= parrots("blu",2)
woo=parrots("woo",3)

print("The species of blu is: ",blu.species)
print("The species of woo is: ",woo.species)

print("The age of {} is {}".format(blu.name,blu.age))
print("The age of {} is {}".format(woo.name,woo.age))