employees_dict = {
    "emp_id" = 95,
    "emp_name" = "Krish",
    "emp_Dept" = "Software Engineering",
    "emp_salary" = 1000,
    "emp_exp" = 12
}

employees["emp_joinDt"] = 2025

print(employees["emp_dept"])

for key in employees:
  print(key)

  for value in employees.values():
    print(value)

