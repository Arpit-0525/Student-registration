#!/usr/bin/env python3
"""
Student Registration System
Main entry point for the application

This is a GUI-based student registration system built with Python and Tkinter.
It allows users to add, search, update, and manage student records with profile pictures.

Author: Arpit
Date: 15/07/2024
"""

from gui import StudentRegistrationGUI


def main():
    """Main function to start the Student Registration System"""
    try:
        # Create and run the GUI application
        app = StudentRegistrationGUI()
        app.run()
    except Exception as e:
        print(f"Error starting application: {e}")
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()
