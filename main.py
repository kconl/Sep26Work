"""
Main application entry point for the Employee Management System
"""
from ui import EmployeeUI


def main():
    """Main application entry point"""
    print("Starting Employee Management System...")
    
    try:
        app = EmployeeUI()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
    except Exception as e:
        print(f"\nAn error occurred: {str(e)}")
        print("Please check your database connection and try again.")


if __name__ == "__main__":
    main()
