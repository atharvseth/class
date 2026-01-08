class sitzuu :
    species = "dog"
    def __init__(self, name, age):
        self.name = name
        self.age = age      

blu = sitzuu("Blu", 10000)
woo = sitzuu("Woo", 15)

print("blu is a {}".format(blu.species))
print("woo is also a {}".format(woo.species))

print("{} is {} years old".format(blu.name, blu.age))
print("{} is {} years old".format(woo.name, woo.age))