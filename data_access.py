"""
Data Access Layer for the Employee Management System
"""
import sqlite3
from typing import List, Optional
from models import Employee, Department


class DatabaseConnection:
    """Handles database connection and basic operations"""
    
    def __init__(self, db_path: str = "employees.db"):
        self.db_path = db_path
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_path)
    
    def execute_query(self, query: str, params: tuple = ()):
        """Execute a query and return results"""
        with self.get_connection() as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(query, params)
            return cursor.fetchall()
    
    def execute_update(self, query: str, params: tuple = ()):
        """Execute an update query and return affected rows"""
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
            return cursor.rowcount


class EmployeeDAO:
    """Data Access Object for Employee operations"""
    
    def __init__(self, db_connection: DatabaseConnection):
        self.db = db_connection
    
    def get_all_employees(self) -> List[Employee]:
        """Get all employees"""
        query = """
        SELECT e.id, e.name, e.department_id, e.salary, e.hire_date, e.email,
               d.name as department_name
        FROM employees e
        LEFT JOIN departments d ON e.department_id = d.id
        ORDER BY e.name
        """
        rows = self.db.execute_query(query)
        return [self._row_to_employee(row) for row in rows]
    
    def get_employee_by_id(self, employee_id: int) -> Optional[Employee]:
        """Get employee by ID"""
        query = """
        SELECT e.id, e.name, e.department_id, e.salary, e.hire_date, e.email,
               d.name as department_name
        FROM employees e
        LEFT JOIN departments d ON e.department_id = d.id
        WHERE e.id = ?
        """
        rows = self.db.execute_query(query, (employee_id,))
        if rows:
            return self._row_to_employee(rows[0])
        return None
    
    def create_employee(self, employee: Employee) -> int:
        """Create a new employee"""
        query = """
        INSERT INTO employees (name, department_id, salary, hire_date, email)
        VALUES (?, ?, ?, ?, ?)
        """
        params = (
            employee.name,
            employee.department_id,
            employee.salary,
            employee.hire_date,
            employee.email
        )
        self.db.execute_update(query, params)
        
        # Get the ID of the created employee
        query = "SELECT last_insert_rowid()"
        result = self.db.execute_query(query)
        return result[0][0] if result else None
    
    def update_employee(self, employee: Employee) -> bool:
        """Update an existing employee"""
        query = """
        UPDATE employees 
        SET name = ?, department_id = ?, salary = ?, hire_date = ?, email = ?
        WHERE id = ?
        """
        params = (
            employee.name,
            employee.department_id,
            employee.salary,
            employee.hire_date,
            employee.email,
            employee.id
        )
        affected_rows = self.db.execute_update(query, params)
        return affected_rows > 0
    
    def delete_employee(self, employee_id: int) -> bool:
        """Delete an employee"""
        query = "DELETE FROM employees WHERE id = ?"
        affected_rows = self.db.execute_update(query, (employee_id,))
        return affected_rows > 0
    
    def _row_to_employee(self, row) -> Employee:
        """Convert database row to Employee object"""
        return Employee(
            id=row['id'],
            name=row['name'],
            department_id=row['department_id'],
            salary=row['salary'],
            hire_date=row['hire_date'],
            email=row['email']
        )


class DepartmentDAO:
    """Data Access Object for Department operations"""
    
    def __init__(self, db_connection: DatabaseConnection):
        self.db = db_connection
    
    def get_all_departments(self) -> List[Department]:
        """Get all departments"""
        query = "SELECT id, name FROM departments ORDER BY name"
        rows = self.db.execute_query(query)
        return [Department(id=row['id'], name=row['name']) for row in rows]
    
    def get_department_by_id(self, department_id: int) -> Optional[Department]:
        """Get department by ID"""
        query = "SELECT id, name FROM departments WHERE id = ?"
        rows = self.db.execute_query(query, (department_id,))
        if rows:
            row = rows[0]
            return Department(id=row['id'], name=row['name'])
        return None
    
    def create_department(self, department: Department) -> int:
        """Create a new department"""
        query = "INSERT INTO departments (name) VALUES (?)"
        self.db.execute_update(query, (department.name,))
        
        # Get the ID of the created department
        query = "SELECT last_insert_rowid()"
        result = self.db.execute_query(query)
        return result[0][0] if result else None
    
    def update_department(self, department: Department) -> bool:
        """Update an existing department"""
        query = "UPDATE departments SET name = ? WHERE id = ?"
        affected_rows = self.db.execute_update(query, (department.name, department.id))
        return affected_rows > 0
    
    def delete_department(self, department_id: int) -> bool:
        """Delete a department"""
        query = "DELETE FROM departments WHERE id = ?"
        affected_rows = self.db.execute_update(query, (department_id,))
        return affected_rows > 0
