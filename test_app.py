#!/usr/bin/env python3
"""
Test script for Student Registration System
This script tests the basic functionality of the modular components
"""

import sys
import os

def test_imports():
    """Test if all modules can be imported successfully"""
    try:
        print("Testing module imports...")
        
        # Test config import
        from config import BACKGROUND, FRAME_BG, FRAME_FG
        print("✓ config.py imported successfully")
        
        # Test database import
        from database import StudentDatabase
        print("✓ database.py imported successfully")
        
        # Test utils import
        from utils import validate_student_data, format_date
        print("✓ utils.py imported successfully")
        
        # Test GUI import
        from gui import StudentRegistrationGUI
        print("✓ gui.py imported successfully")
        
        print("\nAll modules imported successfully!")
        return True
        
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

def test_database():
    """Test database functionality"""
    try:
        print("\nTesting database functionality...")
        
        from database import StudentDatabase
        
        # Create database instance
        db = StudentDatabase()
        print("✓ Database instance created")
        
        # Test registration number generation
        reg_num = db.get_next_registration_number()
        print(f"✓ Next registration number: {reg_num}")
        
        print("✓ Database functionality working!")
        return True
        
    except Exception as e:
        print(f"✗ Database test failed: {e}")
        return False

def test_utils():
    """Test utility functions"""
    try:
        print("\nTesting utility functions...")
        
        from utils import validate_student_data, format_date
        from datetime import date
        
        # Test date formatting
        today = date.today()
        formatted_date = format_date(today)
        print(f"✓ Date formatting: {today} -> {formatted_date}")
        
        # Test data validation
        test_data = {
            'name': 'Test Student',
            'class': '10',
            'dob': '01/01/2000',
            'religion': 'Test',
            'skill': 'Programming',
            'father_name': 'Test Father',
            'mother_name': 'Test Mother',
            'father_occupation': 'Engineer',
            'mother_occupation': 'Doctor'
        }
        
        is_valid, message = validate_student_data(test_data)
        if is_valid:
            print("✓ Data validation working")
        else:
            print(f"✗ Data validation failed: {message}")
            return False
            
        print("✓ Utility functions working!")
        return True
        
    except Exception as e:
        print(f"✗ Utility test failed: {e}")
        return False

def main():
    """Main test function"""
    print("=" * 50)
    print("Student Registration System - Module Tests")
    print("=" * 50)
    
    # Run tests
    tests_passed = 0
    total_tests = 3
    
    if test_imports():
        tests_passed += 1
    
    if test_database():
        tests_passed += 1
        
    if test_utils():
        tests_passed += 1
    
    # Results
    print("\n" + "=" * 50)
    print(f"Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The modular structure is working correctly.")
        print("\nYou can now run the application with:")
        print("  python main_new.py")
    else:
        print("❌ Some tests failed. Please check the error messages above.")
        print("\nMake sure all dependencies are installed:")
        print("  pip install -r requirements.txt")
    
    print("=" * 50)

if __name__ == "__main__":
    main()
