from employee import Employee 
from developer import Developer
from manager import Manager

employees = [
    Employee(101,"john","john@example.com"),
    Developer(201,"peter","peter@example.com","python"),
    Manager(301,"kiran","kiran@example.com",5)
]

for employee in employees:
    print(employee.display_details())