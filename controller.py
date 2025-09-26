"""
Controller for the Employee Management System
Handles business logic and coordinates between UI and data access layer
"""
from typing import List, Optional
from models import Employee, Department
from data_access import DatabaseConnection, EmployeeDAO, DepartmentDAO


class EmployeeController:
    """Controller for employee operations"""
    
    def __init__(self):
        self.db_connection = DatabaseConnection()
        self.employee_dao = EmployeeDAO(self.db_connection)
        self.department_dao = DepartmentDAO(self.db_connection)
    
    def get_all_employees(self) -> List[Employee]:
        """Get all employees"""
        return self.employee_dao.get_all_employees()
    
    def get_employee_by_id(self, employee_id: int) -> Optional[Employee]:
        """Get employee by ID"""
        return self.employee_dao.get_employee_by_id(employee_id)
    
    def create_employee(self, name: str, department_id: int, salary: float, 
                       hire_date: str, email: str = None) -> tuple[bool, str]:
        """Create a new employee with validation"""
        try:
            # Validate input
            if not name or not name.strip():
                return False, "Employee name is required"
            
            if salary is not None and salary < 0:
                return False, "Salary cannot be negative"
            
            if hire_date and not self._is_valid_date(hire_date):
                return False, "Invalid date format. Use YYYY-MM-DD"
            
            # Check if department exists
            department = self.department_dao.get_department_by_id(department_id)
            if not department:
                return False, f"Department with ID {department_id} does not exist"
            
            # Create employee
            employee = Employee(
                name=name.strip(),
                department_id=department_id,
                salary=salary,
                hire_date=hire_date,
                email=email.strip() if email else None
            )
            
            employee_id = self.employee_dao.create_employee(employee)
            return True, f"Employee created successfully with ID: {employee_id}"
            
        except Exception as e:
            return False, f"Error creating employee: {str(e)}"
    
    def update_employee(self, employee_id: int, name: str, department_id: int, 
                       salary: float, hire_date: str, email: str = None) -> tuple[bool, str]:
        """Update an existing employee with validation"""
        try:
            # Check if employee exists
            existing_employee = self.employee_dao.get_employee_by_id(employee_id)
            if not existing_employee:
                return False, f"Employee with ID {employee_id} does not exist"
            
            # Validate input
            if not name or not name.strip():
                return False, "Employee name is required"
            
            if salary is not None and salary < 0:
                return False, "Salary cannot be negative"
            
            if hire_date and not self._is_valid_date(hire_date):
                return False, "Invalid date format. Use YYYY-MM-DD"
            
            # Check if department exists
            department = self.department_dao.get_department_by_id(department_id)
            if not department:
                return False, f"Department with ID {department_id} does not exist"
            
            # Update employee
            employee = Employee(
                id=employee_id,
                name=name.strip(),
                department_id=department_id,
                salary=salary,
                hire_date=hire_date,
                email=email.strip() if email else None
            )
            
            success = self.employee_dao.update_employee(employee)
            if success:
                return True, "Employee updated successfully"
            else:
                return False, "Failed to update employee"
                
        except Exception as e:
            return False, f"Error updating employee: {str(e)}"
    
    def delete_employee(self, employee_id: int) -> tuple[bool, str]:
        """Delete an employee"""
        try:
            # Check if employee exists
            existing_employee = self.employee_dao.get_employee_by_id(employee_id)
            if not existing_employee:
                return False, f"Employee with ID {employee_id} does not exist"
            
            success = self.employee_dao.delete_employee(employee_id)
            if success:
                return True, f"Employee {existing_employee.name} deleted successfully"
            else:
                return False, "Failed to delete employee"
                
        except Exception as e:
            return False, f"Error deleting employee: {str(e)}"
    
    def get_all_departments(self) -> List[Department]:
        """Get all departments"""
        return self.department_dao.get_all_departments()
    
    def get_department_by_id(self, department_id: int) -> Optional[Department]:
        """Get department by ID"""
        return self.department_dao.get_department_by_id(department_id)
    
    def create_department(self, name: str) -> tuple[bool, str]:
        """Create a new department"""
        try:
            if not name or not name.strip():
                return False, "Department name is required"
            
            department = Department(name=name.strip())
            department_id = self.department_dao.create_department(department)
            return True, f"Department created successfully with ID: {department_id}"
            
        except Exception as e:
            return False, f"Error creating department: {str(e)}"
    
    def update_department(self, department_id: int, name: str) -> tuple[bool, str]:
        """Update an existing department"""
        try:
            if not name or not name.strip():
                return False, "Department name is required"
            
            department = Department(id=department_id, name=name.strip())
            success = self.department_dao.update_department(department)
            if success:
                return True, "Department updated successfully"
            else:
                return False, "Failed to update department"
                
        except Exception as e:
            return False, f"Error updating department: {str(e)}"
    
    def delete_department(self, department_id: int) -> tuple[bool, str]:
        """Delete a department"""
        try:
            # Check if department exists
            existing_department = self.department_dao.get_department_by_id(department_id)
            if not existing_department:
                return False, f"Department with ID {department_id} does not exist"
            
            # Check if any employees are using this department
            employees = self.employee_dao.get_all_employees()
            employees_in_dept = [e for e in employees if e.department_id == department_id]
            if employees_in_dept:
                return False, f"Cannot delete department. {len(employees_in_dept)} employee(s) are still assigned to this department."
            
            success = self.department_dao.delete_department(department_id)
            if success:
                return True, f"Department {existing_department.name} deleted successfully"
            else:
                return False, "Failed to delete department"
                
        except Exception as e:
            return False, f"Error deleting department: {str(e)}"
    
    def _is_valid_date(self, date_str: str) -> bool:
        """Validate date format"""
        try:
            from datetime import datetime
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            return False
