"""
Model classes for the Employee Management System
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class Department:
    """Department model"""
    id: Optional[int] = None
    name: str = ""


@dataclass
class Employee:
    """Employee model"""
    id: Optional[int] = None
    name: str = ""
    department_id: Optional[int] = None
    salary: Optional[float] = None
    hire_date: Optional[str] = None
    email: Optional[str] = None
    
    def __post_init__(self):
        """Validate data after initialization"""
        if self.salary is not None and self.salary < 0:
            raise ValueError("Salary cannot be negative")
        
        if self.hire_date and not self._is_valid_date(self.hire_date):
            raise ValueError("Invalid date format. Use YYYY-MM-DD")
    
    def _is_valid_date(self, date_str: str) -> bool:
        """Validate date format"""
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return True
        except ValueError:
            return False
