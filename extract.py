import json
def extract_data(file_name):
    with open("JSON/employees.json", "r") as file:
        employees = json.load(file)
    return employees