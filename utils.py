"""
Utility functions for Student Registration System
"""

import os
from PIL import Image
from config import STUDENT_IMAGES_DIR


def ensure_images_directory():
    """Ensure the Student Images directory exists"""
    if not os.path.exists(STUDENT_IMAGES_DIR):
        os.makedirs(STUDENT_IMAGES_DIR)


def save_profile_image(image, registration_number):
    """Save profile image with registration number as filename"""
    try:
        ensure_images_directory()
        image_path = os.path.join(STUDENT_IMAGES_DIR, f"{registration_number}.jpg")
        image.save(image_path)
        return True
    except Exception as e:
        print(f"Error saving profile image: {e}")
        return False


def load_profile_image(registration_number):
    """Load profile image for a given registration number"""
    try:
        image_path = os.path.join(STUDENT_IMAGES_DIR, f"{registration_number}.jpg")
        if os.path.exists(image_path):
            return Image.open(image_path)
        return None
    except Exception as e:
        print(f"Error loading profile image: {e}")
        return None


def validate_student_data(student_data):
    """Validate that all required student data fields are filled"""
    required_fields = [
        'name', 'class', 'dob', 'religion', 'skill',
        'father_name', 'mother_name', 'father_occupation', 'mother_occupation'
    ]
    
    for field in required_fields:
        if not student_data.get(field) or student_data[field] == "Select Class":
            return False, f"Missing or invalid {field}"
    
    return True, "All fields are valid"


def format_date(date_obj):
    """Format date object to string"""
    try:
        return date_obj.strftime("%d/%m/%Y")
    except:
        return str(date_obj)
