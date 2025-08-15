"""
Database module for Student Registration System
Handles Excel file operations and data management
"""

import openpyxl
from openpyxl import Workbook
import pathlib
from config import STUDENT_DATA_FILE, EXCEL_HEADERS, STUDENT_IMAGES_DIR


class StudentDatabase:
    def __init__(self):
        self.file_path = STUDENT_DATA_FILE
        self.initialize_database()
    
    def initialize_database(self):
        """Initialize the Excel database with headers if it doesn't exist"""
        file = pathlib.Path(self.file_path)
        if not file.exists():
            file = Workbook()
            sheet = file.active
            
            # Add headers
            for col, header in enumerate(EXCEL_HEADERS, 1):
                sheet.cell(row=1, column=col, value=header)
            
            file.save(self.file_path)
    
    def get_next_registration_number(self):
        """Get the next available registration number"""
        try:
            file = openpyxl.load_workbook(self.file_path)
            sheet = file.active
            row = sheet.max_row
            max_row_value = sheet.cell(row=row, column=1).value
            return max_row_value + 1 if max_row_value else 1
        except:
            return 1
    
    def save_student(self, student_data):
        """Save student data to Excel file"""
        try:
            file = openpyxl.load_workbook(self.file_path)
            sheet = file.active
            
            # Add student data
            sheet.cell(column=1, row=sheet.max_row + 1, value=student_data['registration'])
            sheet.cell(column=2, row=sheet.max_row, value=student_data['name'])
            sheet.cell(column=3, row=sheet.max_row, value=student_data['class'])
            sheet.cell(column=4, row=sheet.max_row, value=student_data['gender'])
            sheet.cell(column=5, row=sheet.max_row, value=student_data['dob'])
            sheet.cell(column=6, row=sheet.max_row, value=student_data['registration_date'])
            sheet.cell(column=7, row=sheet.max_row, value=student_data['religion'])
            sheet.cell(column=8, row=sheet.max_row, value=student_data['skill'])
            sheet.cell(column=9, row=sheet.max_row, value=student_data['father_name'])
            sheet.cell(column=10, row=sheet.max_row, value=student_data['mother_name'])
            sheet.cell(column=11, row=sheet.max_row, value=student_data['father_occupation'])
            sheet.cell(column=12, row=sheet.max_row, value=student_data['mother_occupation'])
            
            file.save(self.file_path)
            return True
        except Exception as e:
            print(f"Error saving student data: {e}")
            return False
    
    def search_student(self, registration_number):
        """Search for a student by registration number"""
        try:
            file = openpyxl.load_workbook(self.file_path)
            sheet = file.active
            
            for row in sheet.rows:
                if row[0].value == int(registration_number):
                    # Extract row number
                    reg_no_position = str(row[0])[15:-1]
                    reg_number = str(row[0])[16:-1]
                    
                    # Get all student data
                    student_data = {
                        'registration': sheet.cell(row=int(reg_number), column=1).value,
                        'name': sheet.cell(row=int(reg_number), column=2).value,
                        'class': sheet.cell(row=int(reg_number), column=3).value,
                        'gender': sheet.cell(row=int(reg_number), column=4).value,
                        'dob': sheet.cell(row=int(reg_number), column=5).value,
                        'registration_date': sheet.cell(row=int(reg_number), column=6).value,
                        'religion': sheet.cell(row=int(reg_number), column=7).value,
                        'skill': sheet.cell(row=int(reg_number), column=8).value,
                        'father_name': sheet.cell(row=int(reg_number), column=9).value,
                        'mother_name': sheet.cell(row=int(reg_number), column=10).value,
                        'father_occupation': sheet.cell(row=int(reg_number), column=11).value,
                        'mother_occupation': sheet.cell(row=int(reg_number), column=12).value
                    }
                    return student_data
            
            return None
        except Exception as e:
            print(f"Error searching student: {e}")
            return None
    
    def update_student(self, student_data):
        """Update existing student data"""
        try:
            file = openpyxl.load_workbook(self.file_path)
            sheet = file.active
            
            # Find the student row
            for row in sheet.rows:
                if row[0].value == student_data['registration']:
                    reg_no_position = str(row[0])[15:-1]
                    reg_number = str(row[0])[16:-1]
                    
                    # Update student data
                    sheet.cell(column=2, row=int(reg_number), value=student_data['name'])
                    sheet.cell(column=3, row=int(reg_number), value=student_data['class'])
                    sheet.cell(column=4, row=int(reg_number), value=student_data['gender'])
                    sheet.cell(column=5, row=int(reg_number), value=student_data['dob'])
                    sheet.cell(column=6, row=int(reg_number), value=student_data['registration_date'])
                    sheet.cell(column=7, row=int(reg_number), value=student_data['religion'])
                    sheet.cell(column=8, row=int(reg_number), value=student_data['skill'])
                    sheet.cell(column=9, row=int(reg_number), value=student_data['father_name'])
                    sheet.cell(column=10, row=int(reg_number), value=student_data['mother_name'])
                    sheet.cell(column=11, row=int(reg_number), value=student_data['father_occupation'])
                    sheet.cell(column=12, row=int(reg_number), value=student_data['mother_occupation'])
                    
                    file.save(self.file_path)
                    return True
            
            return False
        except Exception as e:
            print(f"Error updating student data: {e}")
            return False
