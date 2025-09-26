"""
User Interface for the Employee Management System
Provides a console-based interface for CRUD operations
"""
from typing import List, Optional
from controller import EmployeeController
from models import Employee, Department


class EmployeeUI:
    """User Interface for employee management"""
    
    def __init__(self):
        self.controller = EmployeeController()
    
    def run(self):
        """Main application loop"""
        while True:
            self.display_main_menu()
            choice = input("Enter your choice (1-7): ").strip()
            
            if choice == '1':
                self.view_employees()
            elif choice == '2':
                self.add_employee()
            elif choice == '3':
                self.update_employee()
            elif choice == '4':
                self.delete_employee()
            elif choice == '5':
                self.view_departments()
            elif choice == '6':
                self.manage_departments()
            elif choice == '7':
                print("Thank you for using the Employee Management System!")
                break
            else:
                print("Invalid choice. Please try again.")
            
            input("\nPress Enter to continue...")
    
    def display_main_menu(self):
        """Display the main menu"""
        print("\n" + "="*50)
        print("EMPLOYEE MANAGEMENT SYSTEM")
        print("="*50)
        print("1. View All Employees")
        print("2. Add New Employee")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. View Departments")
        print("6. Manage Departments")
        print("7. Exit")
        print("="*50)
    
    def view_employees(self):
        """Display all employees"""
        print("\n" + "-"*80)
        print("EMPLOYEES")
        print("-"*80)
        
        employees = self.controller.get_all_employees()
        if not employees:
            print("No employees found.")
            return
        
        print(f"{'ID':<5} {'Name':<20} {'Department':<15} {'Salary':<12} {'Hire Date':<12} {'Email':<20}")
        print("-"*80)
        
        for emp in employees:
            dept_name = self._get_department_name(emp.department_id)
            salary_str = f"${emp.salary:,.2f}" if emp.salary else "N/A"
            hire_date = emp.hire_date if emp.hire_date else "N/A"
            email = emp.email if emp.email else "N/A"
            
            print(f"{emp.id:<5} {emp.name:<20} {dept_name:<15} {salary_str:<12} {hire_date:<12} {email:<20}")
    
    def add_employee(self):
        """Add a new employee"""
        print("\n" + "-"*50)
        print("ADD NEW EMPLOYEE")
        print("-"*50)
        
        # Get employee details
        name = input("Enter employee name: ").strip()
        if not name:
            print("Error: Employee name is required.")
            return
        
        # Show departments
        departments = self.controller.get_all_departments()
        if not departments:
            print("Error: No departments available. Please create a department first.")
            return
        
        print("\nAvailable departments:")
        for dept in departments:
            print(f"{dept.id}. {dept.name}")
        
        try:
            dept_id = int(input("Enter department ID: "))
        except ValueError:
            print("Error: Invalid department ID.")
            return
        
        try:
            salary_input = input("Enter salary (optional, press Enter to skip): ").strip()
            salary = float(salary_input) if salary_input else None
        except ValueError:
            print("Error: Invalid salary format.")
            return
        
        hire_date = input("Enter hire date (YYYY-MM-DD, optional): ").strip()
        email = input("Enter email (optional): ").strip()
        
        # Create employee
        success, message = self.controller.create_employee(name, dept_id, salary, hire_date, email)
        print(f"\n{message}")
    
    def update_employee(self):
        """Update an existing employee"""
        print("\n" + "-"*50)
        print("UPDATE EMPLOYEE")
        print("-"*50)
        
        # Show employees
        employees = self.controller.get_all_employees()
        if not employees:
            print("No employees found.")
            return
        
        print("Available employees:")
        for emp in employees:
            dept_name = self._get_department_name(emp.department_id)
            print(f"{emp.id}. {emp.name} ({dept_name})")
        
        try:
            emp_id = int(input("\nEnter employee ID to update: "))
        except ValueError:
            print("Error: Invalid employee ID.")
            return
        
        # Get current employee
        employee = self.controller.get_employee_by_id(emp_id)
        if not employee:
            print(f"Error: Employee with ID {emp_id} not found.")
            return
        
        print(f"\nCurrent details for {employee.name}:")
        print(f"Name: {employee.name}")
        print(f"Department ID: {employee.department_id}")
        print(f"Salary: {employee.salary}")
        print(f"Hire Date: {employee.hire_date}")
        print(f"Email: {employee.email}")
        
        # Get updated details
        name = input(f"\nEnter new name (current: {employee.name}): ").strip() or employee.name
        
        # Show departments
        departments = self.controller.get_all_departments()
        print("\nAvailable departments:")
        for dept in departments:
            print(f"{dept.id}. {dept.name}")
        
        try:
            dept_id_input = input(f"Enter new department ID (current: {employee.department_id}): ").strip()
            dept_id = int(dept_id_input) if dept_id_input else employee.department_id
        except ValueError:
            print("Error: Invalid department ID.")
            return
        
        try:
            salary_input = input(f"Enter new salary (current: {employee.salary}): ").strip()
            salary = float(salary_input) if salary_input else employee.salary
        except ValueError:
            print("Error: Invalid salary format.")
            return
        
        hire_date = input(f"Enter new hire date (current: {employee.hire_date}): ").strip() or employee.hire_date
        email = input(f"Enter new email (current: {employee.email}): ").strip() or employee.email
        
        # Update employee
        success, message = self.controller.update_employee(emp_id, name, dept_id, salary, hire_date, email)
        print(f"\n{message}")
    
    def delete_employee(self):
        """Delete an employee"""
        print("\n" + "-"*50)
        print("DELETE EMPLOYEE")
        print("-"*50)
        
        # Show employees
        employees = self.controller.get_all_employees()
        if not employees:
            print("No employees found.")
            return
        
        print("Available employees:")
        for emp in employees:
            dept_name = self._get_department_name(emp.department_id)
            print(f"{emp.id}. {emp.name} ({dept_name})")
        
        try:
            emp_id = int(input("\nEnter employee ID to delete: "))
        except ValueError:
            print("Error: Invalid employee ID.")
            return
        
        # Confirm deletion
        employee = self.controller.get_employee_by_id(emp_id)
        if not employee:
            print(f"Error: Employee with ID {emp_id} not found.")
            return
        
        confirm = input(f"\nAre you sure you want to delete {employee.name}? (yes/no): ").strip().lower()
        if confirm == 'yes':
            success, message = self.controller.delete_employee(emp_id)
            print(f"\n{message}")
        else:
            print("Deletion cancelled.")
    
    def view_departments(self):
        """Display all departments"""
        print("\n" + "-"*50)
        print("DEPARTMENTS")
        print("-"*50)
        
        departments = self.controller.get_all_departments()
        if not departments:
            print("No departments found.")
            return
        
        print(f"{'ID':<5} {'Name':<30}")
        print("-"*50)
        
        for dept in departments:
            print(f"{dept.id:<5} {dept.name:<30}")
    
    def manage_departments(self):
        """Manage departments (add, update, delete)"""
        while True:
            print("\n" + "-"*50)
            print("DEPARTMENT MANAGEMENT")
            print("-"*50)
            print("1. Add Department")
            print("2. Update Department")
            print("3. Delete Department")
            print("4. Back to Main Menu")
            
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == '1':
                self.add_department()
            elif choice == '2':
                self.update_department()
            elif choice == '3':
                self.delete_department()
            elif choice == '4':
                break
            else:
                print("Invalid choice. Please try again.")
            
            input("\nPress Enter to continue...")
    
    def add_department(self):
        """Add a new department"""
        print("\n" + "-"*30)
        print("ADD NEW DEPARTMENT")
        print("-"*30)
        
        name = input("Enter department name: ").strip()
        if not name:
            print("Error: Department name is required.")
            return
        
        success, message = self.controller.create_department(name)
        print(f"\n{message}")
    
    def update_department(self):
        """Update an existing department"""
        print("\n" + "-"*30)
        print("UPDATE DEPARTMENT")
        print("-"*30)
        
        departments = self.controller.get_all_departments()
        if not departments:
            print("No departments found.")
            return
        
        print("Available departments:")
        for dept in departments:
            print(f"{dept.id}. {dept.name}")
        
        try:
            dept_id = int(input("\nEnter department ID to update: "))
        except ValueError:
            print("Error: Invalid department ID.")
            return
        
        department = self.controller.get_department_by_id(dept_id)
        if not department:
            print(f"Error: Department with ID {dept_id} not found.")
            return
        
        name = input(f"Enter new name (current: {department.name}): ").strip()
        if not name:
            print("Error: Department name is required.")
            return
        
        success, message = self.controller.update_department(dept_id, name)
        print(f"\n{message}")
    
    def delete_department(self):
        """Delete a department"""
        print("\n" + "-"*30)
        print("DELETE DEPARTMENT")
        print("-"*30)
        
        departments = self.controller.get_all_departments()
        if not departments:
            print("No departments found.")
            return
        
        print("Available departments:")
        for dept in departments:
            print(f"{dept.id}. {dept.name}")
        
        try:
            dept_id = int(input("\nEnter department ID to delete: "))
        except ValueError:
            print("Error: Invalid department ID.")
            return
        
        department = self.controller.get_department_by_id(dept_id)
        if not department:
            print(f"Error: Department with ID {dept_id} not found.")
            return
        
        confirm = input(f"\nAre you sure you want to delete {department.name}? (yes/no): ").strip().lower()
        if confirm == 'yes':
            success, message = self.controller.delete_department(dept_id)
            print(f"\n{message}")
        else:
            print("Deletion cancelled.")
    
    def _get_department_name(self, department_id: Optional[int]) -> str:
        """Get department name by ID"""
        if department_id is None:
            return "N/A"
        
        department = self.controller.get_department_by_id(department_id)
        return department.name if department else "Unknown"
