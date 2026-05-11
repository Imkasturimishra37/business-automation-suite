# -*- coding: utf-8 -*-
"""
Created on Sat May  9 18:40:56 2026

@author: ADMIN
"""

import pandas as pd

# Load employee dataset
df = pd.read_csv(r"C:\Users\ADMIN\Desktop\project\business_automation_suite\employees.csv")

# Display first 5 rows
print(df.head())



# Function to display all employees
def show_employees():
    print("\nEmployee Records:\n")
    print(df)


# Calling function
show_employees()
# Function to add employee
def add_employee():
    
    global df
    
    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    salary = int(input("Enter Salary: "))
    joining = input("Enter Joining Date (YYYY-MM-DD): ")
    email = input("Enter Email: ")

    
    new_employee = {
        "Employee_ID": emp_id,
        "Name": name,
        "Department": dept,
        "Salary": salary,
        "Joining_Date": joining,
        "Email": email
    }

    
import pandas as pd

# Load employee dataset
df = pd.read_csv("employees.csv")


# Function to show employees
def show_employees():
    print("\nEmployee Records:\n")
    print(df)


# Function to add employee
def add_employee():
    
    global df
    
    emp_id = int(input("Enter Employee ID: "))
    name = input("Enter Name: ")
    dept = input("Enter Department: ")
    salary = int(input("Enter Salary: "))
    joining = input("Enter Joining Date (YYYY-MM-DD): ")
    email = input("Enter Email: ")

    
    new_employee = {
        "Employee_ID": emp_id,
        "Name": name,
        "Department": dept,
        "Salary": salary,
        "Joining_Date": joining,
        "Email": email
    }

    
    df = pd.concat([df, pd.DataFrame([new_employee])], ignore_index=True)

    
    df.to_csv("employees.csv", index=False)

    print("\nEmployee Added Successfully!")


# Calling function
add_employee()

# Show updated records
show_employees()
# Function to search employee
def search_employee():

    emp_id = int(input("\nEnter Employee ID to Search: "))

    result = df[df["Employee_ID"] == emp_id]

    if result.empty:
        print("\nEmployee Not Found")
    else:
        print("\nEmployee Found:\n")
        print(result)


# Calling functions
search_employee()

# Function to update employee
def update_employee():

    global df

    emp_id = int(input("Enter Employee ID to Update: "))

    
    if emp_id in df["Employee_ID"].values:

        new_department = input("Enter New Department: ")
        new_salary = int(input("Enter New Salary: "))

        
        df.loc[df["Employee_ID"] == emp_id, "Department"] = new_department
        df.loc[df["Employee_ID"] == emp_id, "Salary"] = new_salary

        
        df.to_csv("employees.csv", index=False)

        print("\nEmployee Updated Successfully!")

    else:
        print("\nEmployee Not Found")


# Calling function
update_employee()

# Show updated dataset
print("\nUpdated Employee Records:\n")
print(df.head())

# Function to delete employee
def delete_employee():

    global df

    emp_id = int(input("Enter Employee ID to Delete: "))

    
    if emp_id in df["Employee_ID"].values:

        
        df = df[df["Employee_ID"] != emp_id]

        
        df.to_csv("employees.csv", index=False)

        print("\nEmployee Deleted Successfully!")

    else:
        print("\nEmployee Not Found")


# Calling function
delete_employee()

# Display updated records
print("\nUpdated Employee Records:\n")
print(df.head())


# MENU SYSTEM
while True:

    print("\n====== EMPLOYEE MANAGEMENT SYSTEM ======")
    print("1. Show Employees")
    print("2. Add Employee")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        show_employees()

    elif choice == "2":
        add_employee()

    elif choice == "3":
        search_employee()

    elif choice == "4":
        update_employee()

    elif choice == "5":
        delete_employee()

    elif choice == "6":
        print("\nThank You!")
        break

    else:
        print("\nInvalid Choice")