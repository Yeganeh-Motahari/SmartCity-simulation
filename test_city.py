from Smart_city import *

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