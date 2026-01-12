class fruits:
    def __init__(self, name, color): #def init is a constructor
        self.name=name
        self.color=color
    def intro(self):
        print("Hi! My name is", self.name)
aarza=fruits("apple", "red")
aarza.intro()