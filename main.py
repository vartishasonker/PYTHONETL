import json
from functools import reduce
with open('JSON/employee.json', 'r') as file:
    data = json.load(file)
    for emp in data:
        emp["name"] = emp["name"].strip().title()
        emp["department"] = emp.get("department", " ").upper()
        emp["email"] = emp.get("email", " ").lower()
        
        #print(emp["name"])
        #print(emp["department"])
        #print(emp["email"])
y=set()
cleaned_data=[]
for emp in data:
    if emp["id"] not in y:
        y.add(emp["id"])
        cleaned_data.append(emp)
#print(cleaned_data)
for i in cleaned_data:
    if i["salary"] is not int:
        pass
    else:
        i["salary"]=int(i["salary"])
    #print(i["salary"])

for i in cleaned_data:
    if "@" not in i["email"]:
        i["email"] = "invalid email"
    #print(i["email"])

for emp in cleaned_data:
    try:
        salary = float(emp["salary"])
        emp["salary"] = salary * 0.1
        #print(emp["salary"])
    except (TypeError, ValueError):
        print(f"Skipping invalid salary for {emp['name']}: {emp.get('salary')}")
try:
    for i in cleaned_data:
        old_salary=float(i["salary"])
        increement=old_salary+(old_salary*0.1)
        new_salary=old_salary+increement
        print(f"Old Salary: {old_salary}, Increment: {increement}, New Salary: {new_salary}")
except (TypeError, ValueError):
    print(f"Skipping invalid salary for {i['name']}: {i.get('salary')}")

try:
    for i in cleaned_data:
        salary=i["salary"]
    salary=float[i(salary)]
    x=lambda salary: salary*0.1
    print(f"Salary increment is: {x(salary)}")
except (TypeError, ValueError):
    print(f"Skipping invalid salary for {i['name']}: {i.get('salary')}")



for i in cleaned_data:
    high_rating=list(filter(lambda emp: emp["rating"] > 80, cleaned_data))
print("high rating employees:", high_rating)
for i in cleaned_data:
    highest_salary=max(cleaned_data, key=lambda emp: emp["salary"])
print("employee with highest salary:", highest_salary)
for i in cleaned_data:
    lowest_salary=min(cleaned_data, key=lambda emp: emp["salary"])
print("employee with lowest salary:", lowest_salary)
for i in cleaned_data:
    total_salary=sum(emp["salary"] for emp in cleaned_data)
print("total salary of all employees:", total_salary)
for i in cleaned_data:
    total_increement=sum(emp["salary"]*0.1 for emp in cleaned_data)
print("total increement of all employees:", total_increement)
total_increement=reduce(lambda total,emp: total+emp["salary"]*0.1, cleaned_data, 0)
print("total increement of all employees:", total_increement)
total_salary=reduce(lambda total,emp: total+emp["salary"], cleaned_data, 0)
print("total salary of all employees:", total_salary)
total_average=total_salary/len(cleaned_data) 
print("total average of all employees:", total_average)