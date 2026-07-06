from extract import *
import re
from functools import reduce

#cleaned text
def clean_text(employee):
   employee["name"]=employee["name"].strip().title()
   if employee["department"]:
     employee["department"]=employee["department"].strip().upper()
   else:
      employee["department"]="GENERAL"
   employee["email"]=employee["email"].strip().lower()
   return employee
#print(clean_text(x))
def remove_duplicates(employees):
   seen = set()
   cleaned=[]
   for emp in employees:
      if emp["email"] not in seen:
        cleaned.append(emp)
        seen.add(emp["id"])
   return cleaned
def validate_salary(employee):
   valid=[]
   for emp in employee:
    if emp["salary"].isdigit():
        emp["salary"]=int(emp["salary"])
        valid.appen(employee)
    return valid
def validate_email(employee):
   valid=[]
   pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
   for emp in employee:
      if re.match(pattern,emp["email"]):
        valid.append(emp)
   return valid
def increement_salary(employee):
   employee["old_salary"]=employee["salary"]
   employee["increement"]=employee["salary"]*0.1
   employee["new_salary"]=employee["old_salary"]+employee["increement"]
   return employee
def get_high_performance(employee):
   return list(filter(lambda x: x["rating"]>=80,employee))
def generate_kpi(employee,total_records):
   total_increement=reduce(lambda total,emp:total+emp["increement"],employee,0)
   highest_salary=max(emp["new_salary"] for emp in employee)
   lowest_salary=min(emp["new_salary"] for emp in employee)
   return{
      "total_records":total_records,
      "valid_records":len(employee),
      "high_performance":len(get_high_performance(employee)),
      "total_increement":total_increement,
      "highest_salary":highest_salary,
      "lowest_salary":lowest_salary
   }
