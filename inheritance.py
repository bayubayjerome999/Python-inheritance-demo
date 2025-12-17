class Animal:
    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

class Camera:
    def __init__(self):
        self.resolution = "4K"
    
    def take_photo(self):
        print("Capturing photo...")

class Phone:
    def __init__(self):
        self.network = "5G"

    def make_call(self):
        print("Calling...")

class Smartphone(Camera, Phone):
    def __init__(self):
        # Initialize both parent classes
        Camera.__init__(self)
        Phone.__init__(self)

    def show_specs(self):
        print(f"Smartphone Specs: Resolution {self.resolution}, Network {self.network}")

class Vehicle:
    def start_engine(self):
        print("Engine started")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

class ElectricCar(Car):
    def charge(self):
        print("Battery is charging")

class Employee:
    def work(self):
        print("Employee is working")

class Developer(Employee):
    def write_code(self):
        print("Developer is writing code")

class Manager(Employee):
    def schedule_meeting(self):
        print("Manager is scheduling a meeting")

class Person:
    def __init__(self, name):
        self.name = name

class Teacher(Person):
    def teach(self):
        print(f"{self.name} is teaching")

class Researcher:
    def research(self):
        print("Conducting research")

class Professor(Teacher, Researcher):
    def __init__(self, name):
        super().__init__(name) 

    def publish_paper(self):
        print(f"{self.name} published a research paper")


if __name__ == "__main__":
    print("--- Single Inheritance ---")
    d = Dog()
    d.speak() 
    d.bark()

    print("\n--- Multiple Inheritance ---")
    my_phone = Smartphone()
    my_phone.show_specs() 

    print("\n--- Multilevel Inheritance ---")
    tesla = ElectricCar()
    tesla.start_engine() 
    tesla.drive()        
    tesla.charge()       
    print("\n--- Hierarchical Inheritance ---")
    dev = Developer()
    mng = Manager()
    dev.work()
    mng.work() 

    print("\n--- Hybrid Inheritance ---")
    prof = Professor("Dr. Smith")
    prof.teach()    
    prof.research() 
    prof.publish_paper()

