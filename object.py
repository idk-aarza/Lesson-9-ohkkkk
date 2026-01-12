class student:
    grade=10
    fav_subject= "maths"
    
    def introduction(self):
        print("Hi! I am a student")
    
    def details(self):
        print("I study in grade", self.grade , "And my favourite subject is", self.fav_subject)
ob=student()
ob.introduction()
ob.details()