class Parrot:
    species="bird"
    
    def __init__(self, name, age):
        self.name=name
        self.age=age
        
blu=Parrot("Blu", "5")
woo=Parrot("Woo", "3")

print("Blu is a {}". format(blu.species))
print("Woo is also a {}". format(woo.species))

print("Blu's age is {}" .format(blu.age))
print("Woo's age is {}" .format(woo.age))

