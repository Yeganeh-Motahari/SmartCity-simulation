class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Citizen (Person):
    def __init__(self, name, age, job):
        super().__init__(name, age)
        self.job = job
    
    def doing_task(self):
        return f"{self.name} is doing their job as {self.job}"
    
class Employee(Citizen):
    def __init__(self, name, age, job, salary):
        super().__init__(name, age, job)
        self.salary = salary

    def doing_task(self):
        base_task = super().doing_task()
        return f"{base_task} with salary {self.salary}"

class Manager(Employee):
    def __init__(self, name, age, job, salary, hours):
        super().__init__(name, age, job, salary)
        self.hours = hours

    def doing_task(self):
        base_task = super().doing_task()
        return f"{base_task} for {self.hours} hours."

class Vehicle:
    def move(self):
        return "vehicle is moving"
    
class Car(Vehicle):
    def move(self):
        return "car is driving on the road"
    
class Bike(Vehicle):
    def move(self):
        return "bike is peadaling"
    
class Building:
    def __init__(self, name, capacity, btype):
        self.name = name
        self.capacity = capacity
        self.btype = btype
        self.people = []
    
    def add_person(self, person):
        if len(self.people) < self.capacity:
            self.people.append(person)
            return f"{person.name} entered {self.name}"
        else:
            return f"{self.name} is full !"
        
    def remove_person(self, person):
        if person in self.people:
            self.people.remove(person)
            return f"{person.name} left {self.name}"
        
        return f"{person.name} was not in {self.name}"
    
    def get_current_population(self):
        return self.people
    
    def status(self):
        return f"{self.name} ({self.btype}) : {len(self.people)} / {self.capacity} occupied)"
    

class City:
    def __init__(self, name):
        self.name = name
        self.people = []
        self.vehicles = []
        self.buildings = []

    def add_person(self, person):
        self.people.append(person)

    def add_vehicle(self, vehicle):
        self.vehicles.append(vehicle)

    def add_building(self, building):
        self.buildings.append(building)

    def status(self):
        return f"City {self.name} : {len(self.people)} people, {len(self.vehicles)} vehicle, {len(self.buildings)} building"
    
    #حلقه ی رخداد اتفاقات روزانه:
    def simulate_day(self):

        for person in self.people:
            print(person.doing_task()) #مردم کار انجام میدن

        for vehicle in self.vehicles:
            print(vehicle.move()) #وسایل نقلیه حرکت میکنن

        import random
        if random.random() < 0.3:   #سی درصد شانس قطعی برق
            print("Power outage! citizens are notified")
            print("\n--Daily Stats ---")
            print(f"Total people : {len(self.people)}")
            print(f"Total vehicle: {len(self.vehicles)}")
            total_tasks = len(self.people)
            print(f"People performed tasks today : {total_tasks}")
    
#الگوهای طراحی:
#راه حل های اماده برای مشکلات تکراری در نرم افزار:

class CityManager:
    _instance = None     #singleton: که هدفش اینه که از یک کلاس فقط یک نمونه (instance) ساخته بشه — نه بیشتر.
    def __new__(cls, name):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.name = name
            return cls._instance
        
class VehicleFactory:
    @staticmethod   #کارخانه ای برای ساخت مستقیم     factory:
    def create_vehicle(vtype):
        if vtype == "car":
            return Car()
        if vtype == "bike":
            return Bike()
        else:
            return Vehicle()

class PowerGrid:    #observer :  به یک شیء (Subject) اجازه می‌ده که چندین شیء دیگر (Observer) رو از تغییر وضعیت خودش مطلع کنه.
    def __init__(self):
        self.subscribers = []

    def subscribe(self, citizen):
        self.subscribers.append(citizen)
    
    def notify(self, message):
        for sub in self.subscribers:
            print(f"Notify {sub.name} : {message}")

import csv
with open("SmartCity_Management.csv", "w", newline= "", encoding= 'utf-8') as file :
    writer = csv.writer(file)
    writer.writerow(["Person", "Task", "Vehicle", "Move"])



#test1:
#افراد
yeganeh = Citizen("Yeganeh", 20, "Engineer")
parmis = Employee("Parmis", 10, "student", 1000)
amir = Manager("Amir", 49, "teacher", 90000, 7)

print(yeganeh.doing_task())
print(parmis.doing_task())
print(amir.doing_task())

car1 = Car()
bike1 = Bike()

print(car1.move())
print(bike1.move())

school = Building("Farzanegan", 2, "Educational")

print(school.add_person(yeganeh))
print(school.add_person(parmis))
print(school.add_person(amir))


city = City("Tehran")
city.add_person(yeganeh)
city.add_person(parmis)
city.add_person(amir)
city.add_vehicle(car1)
city.add_vehicle(bike1)
city.add_building(school)
print(city.status())

#test2:
grid = PowerGrid()
grid.subscribe(yeganeh)
grid.subscribe(parmis)
grid.subscribe(amir)
grid.notify("power outage in the city")

#test3:
city.simulate_day()