import json
from database import connect_db
#from database import connect_db
def save_json(data):
    with open("output/cleaned_employee.json","w") as file:
        json.dump(data,file,indent=4)
def save_kpi(kpi):
    with open("output/employee_kp.json","w")as file:
        json.dump(kpi,file,ident=4)
def insert_employee(employee):
    connection=connect_db()
    cursor=connection.cursor()
    query=""""
    INSERT INTO employee(id,name,department,old_salary,increement,new_salary,rating,email)
    values(%s,%s,%s,%s,%s,%s,%s,%s)
    """
    for emp in employee:
        cursor.execute(query,(
            emp["id"],
            emp["name"],
            emp["department"],
            emp["old_salary"],
            emp["increement"],
            emp["new_salary"],
            emp["rating"],
            emp["email"]
        ))
    connection.commit()
    cursor.close()
    connection.close()