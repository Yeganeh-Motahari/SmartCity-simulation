#Smart City Simulation

A Python-based Smart City simulation project to practice Object-Oriented Programming (OOP) and Design Patterns.  
This project models a city with citizens, employees, managers, vehicles, and buildings.  
It also implements daily events simulation (work, transportation, power outages) and uses design patterns such as:

- Singleton → CityManager (only one instance)  
- Factory → VehicleFactory (create vehicles dynamically)  
- Observer → PowerGrid (notify all citizens when power goes out)  

---

## 🚀 Features
- Person hierarchy: Person → Citizen → Employee → Manager  
- Vehicles: Car, Bike with polymorphic move()  
- Buildings with capacity & population tracking  
- City management with citizens, vehicles, buildings  
- Daily simulation loop (simulate_day)  
- Power outage notification system (Observer pattern)  
- CSV export for city data logging  




#**************************************************************************************************************************************************************************************************************



یک پروژه‌ی شبیه‌سازی شهر هوشمند با پایتون برای تمرین مفاهیم برنامه‌نویسی شیءگرا (OOP) و الگوهای طراحی.  
در این پروژه یک شهر با اجزای مختلف مدل‌سازی شده است: شهروندان، کارمندان، مدیران، وسایل نقلیه و ساختمان‌ها.  
همچنین رویدادهای روزانه (کار کردن افراد، حرکت وسایل نقلیه، قطعی برق و ...) شبیه‌سازی می‌شوند.  

الگوهای طراحی استفاده‌شده در این پروژه:
- Singleton → فقط یک مدیر شهر (CityManager) وجود دارد  
- Factory → برای ساخت وسایل نقلیه به صورت پویا  
- Observer → اطلاع‌رسانی به همه‌ی شهروندان هنگام قطع برق  

---

## 🚀 امکانات
- سلسله‌مراتب افراد: Person → Citizen → Employee → Manager  
- وسایل نقلیه: Car، Bike با متد چندریختی move()  
- ساختمان‌ها با ظرفیت و مدیریت جمعیت  
- مدیریت شهر با لیست افراد، وسایل نقلیه و ساختمان‌ها  
- حلقه‌ی شبیه‌سازی روزانه (simulate_day)  
- سیستم اطلاع‌رسانی قطعی برق (Observer Pattern)  
- خروجی گرفتن اطلاعات شهر در فایل CSV  
