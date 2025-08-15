"""
GUI module for Student Registration System
Handles all user interface components and layout
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import os
from datetime import date
from config import *
from database import StudentDatabase
from utils import save_profile_image, load_profile_image, validate_student_data, format_date


class StudentRegistrationGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.db = StudentDatabase()
        self.current_image = None
        self.gender = None
        
        self.setup_window()
        self.create_variables()
        self.create_widgets()
        self.setup_layout()
        
    def setup_window(self):
        """Setup the main window"""
        self.root.title(WINDOW_TITLE)
        self.root.geometry(WINDOW_GEOMETRY)
        self.root.config(bg=BACKGROUND)
        
    def create_variables(self):
        """Create and initialize all Tkinter variables"""
        self.registration_var = tk.IntVar()
        self.name_var = tk.StringVar()
        self.class_var = tk.StringVar()
        self.dob_var = tk.StringVar()
        self.religion_var = tk.StringVar()
        self.skill_var = tk.StringVar()
        self.father_name_var = tk.StringVar()
        self.mother_name_var = tk.StringVar()
        self.father_occupation_var = tk.StringVar()
        self.mother_occupation_var = tk.StringVar()
        self.registration_date_var = tk.StringVar()
        self.search_var = tk.StringVar()
        self.gender_var = tk.IntVar()
        
        # Set initial values
        self.registration_date_var.set(format_date(date.today()))
        self.class_var.set("Select Class")
        self.registration_var.set(self.db.get_next_registration_number())
        
    def create_widgets(self):
        """Create all GUI widgets"""
        self.create_header()
        self.create_search_section()
        self.create_student_details_frame()
        self.create_parent_details_frame()
        self.create_image_section()
        self.create_buttons()
        
    def create_header(self):
        """Create header section with email and title"""
        # Email header
        email_label = tk.Label(
            self.root, 
            text=f"Email: {CONTACT_EMAIL}", 
            width=10, height=3, 
            bg="#f0687c", 
            anchor='e'
        )
        email_label.pack(side=tk.TOP, fill=tk.X)
        
        # Main title
        title_label = tk.Label(
            self.root, 
            text="STUDENT REGISTRATION", 
            width=10, height=2, 
            bg="#c36464", 
            fg="#fff", 
            font="arial 20 bold"
        )
        title_label.pack(side=tk.TOP, fill=tk.X)
        
    def create_search_section(self):
        """Create search and update section"""
        # Search entry
        search_entry = tk.Entry(
            self.root, 
            textvariable=self.search_var, 
            width=15, 
            bd=2, 
            font="arial 20"
        )
        search_entry.place(x=820, y=70)
        
        # Search button
        search_btn = tk.Button(
            self.root, 
            text="Search", 
            compound=tk.LEFT, 
            width=15, 
            bg="#68ddfa", 
            font="arial 13 bold", 
            command=self.search_student
        )
        search_btn.place(x=1060, y=66)
        
        # Update button
        update_btn = tk.Button(
            self.root, 
            text="Update", 
            bg="#68ddfa", 
            command=self.update_student
        )
        update_btn.place(x=110, y=64)
        
    def create_student_details_frame(self):
        """Create student details section"""
        # Registration and date
        tk.Label(
            self.root, 
            text="Registration No. :", 
            font="arial 13", 
            fg=FRAME_BG, 
            bg=BACKGROUND
        ).place(x=30, y=150)
        
        tk.Label(
            self.root, 
            text="Date :", 
            font="arial 13", 
            fg=FRAME_BG, 
            bg=BACKGROUND
        ).place(x=500, y=150)
        
        # Registration entry
        reg_entry = tk.Entry(
            self.root, 
            textvariable=self.registration_var, 
            width=15, 
            font="arial 10"
        )
        reg_entry.place(x=160, y=150)
        
        # Date entry
        date_entry = tk.Entry(
            self.root, 
            textvariable=self.registration_date_var, 
            width=15, 
            font="arial 10"
        )
        date_entry.place(x=550, y=150)
        
        # Student details frame
        student_frame = tk.LabelFrame(
            self.root, 
            text="Student's Detail :", 
            font=20, 
            bd=2, 
            width=900, 
            bg=FRAME_BG, 
            fg=FRAME_FG, 
            height=250, 
            relief=tk.GROOVE
        )
        student_frame.place(x=30, y=200)
        
        # Student details labels and entries
        labels = [
            ("Full Name :", 30, 50),
            ("Date of Birth :", 30, 100),
            ("Gender :", 30, 150),
            ("Class :", 500, 50),
            ("Religion :", 500, 100),
            ("Skill :", 500, 150)
        ]
        
        for text, x, y in labels:
            tk.Label(
                student_frame, 
                text=text, 
                font="arial 13", 
                bg=FRAME_BG, 
                fg=FRAME_FG
            ).place(x=x, y=y)
        
        # Name entry
        name_entry = tk.Entry(
            student_frame, 
            textvariable=self.name_var, 
            width=20, 
            font="arial 10"
        )
        name_entry.place(x=160, y=50)
        
        # DOB entry
        dob_entry = tk.Entry(
            student_frame, 
            textvariable=self.dob_var, 
            width=20, 
            font="arial 10"
        )
        dob_entry.place(x=160, y=100)
        
        # Gender radio buttons
        tk.Radiobutton(
            student_frame, 
            text="Male", 
            variable=self.gender_var, 
            value=1, 
            bg=FRAME_BG, 
            fg=FRAME_FG, 
            command=self.set_gender
        ).place(x=150, y=150)
        
        tk.Radiobutton(
            student_frame, 
            text="Female", 
            variable=self.gender_var, 
            value=2, 
            bg=FRAME_BG, 
            fg=FRAME_FG, 
            command=self.set_gender
        ).place(x=200, y=150)
        
        # Religion entry
        religion_entry = tk.Entry(
            student_frame, 
            textvariable=self.religion_var, 
            width=20, 
            font="arial 10"
        )
        religion_entry.place(x=630, y=100)
        
        # Skill entry
        skill_entry = tk.Entry(
            student_frame, 
            textvariable=self.skill_var, 
            width=20, 
            font="arial 10"
        )
        skill_entry.place(x=630, y=150)
        
        # Class combobox
        class_combo = ttk.Combobox(
            student_frame, 
            values=CLASS_OPTIONS, 
            font="Roboto 10", 
            width=17, 
            state="r",
            textvariable=self.class_var
        )
        class_combo.place(x=630, y=50)
        
    def create_parent_details_frame(self):
        """Create parent details section"""
        parent_frame = tk.LabelFrame(
            self.root, 
            text="Parent's Detail :", 
            font=20, 
            bd=2, 
            width=900, 
            bg=FRAME_BG, 
            fg=FRAME_FG, 
            height=220, 
            relief=tk.GROOVE
        )
        parent_frame.place(x=30, y=470)
        
        # Parent details labels
        parent_labels = [
            ("Father's Name :", 30, 50),
            ("Occupation :", 30, 100),
            ("Mother's Name :", 500, 50),
            ("Occupation :", 500, 100)
        ]
        
        for text, x, y in parent_labels:
            tk.Label(
                parent_frame, 
                text=text, 
                font="arial 13", 
                bg=FRAME_BG, 
                fg=FRAME_FG
            ).place(x=x, y=y)
        
        # Father's name entry
        father_entry = tk.Entry(
            parent_frame, 
            textvariable=self.father_name_var, 
            width=20, 
            font="arial 10"
        )
        father_entry.place(x=160, y=50)
        
        # Father's occupation entry
        father_occ_entry = tk.Entry(
            parent_frame, 
            textvariable=self.father_occupation_var, 
            width=20, 
            font="arial 10"
        )
        father_occ_entry.place(x=160, y=100)
        
        # Mother's name entry
        mother_entry = tk.Entry(
            parent_frame, 
            textvariable=self.mother_name_var, 
            width=20, 
            font="arial 10"
        )
        mother_entry.place(x=630, y=50)
        
        # Mother's occupation entry
        mother_occ_entry = tk.Entry(
            parent_frame, 
            textvariable=self.mother_occupation_var, 
            width=20, 
            font="arial 10"
        )
        mother_occ_entry.place(x=630, y=100)
        
    def create_image_section(self):
        """Create image display and upload section"""
        # Image frame
        self.image_frame = tk.Frame(
            self.root, 
            bd=3, 
            bg="black", 
            width=200, 
            height=200, 
            relief=tk.GROOVE
        )
        self.image_frame.place(x=1000, y=150)
        
        # Image label
        self.image_label = tk.Label(self.image_frame, bg="black")
        self.image_label.place(x=0, y=0)
        
    def create_buttons(self):
        """Create action buttons"""
        # Upload button
        upload_btn = tk.Button(
            self.root, 
            text="Upload", 
            width=19, 
            height=2, 
            font="arial 12 bold", 
            bg="lightblue", 
            command=self.upload_image
        )
        upload_btn.place(x=1000, y=370)
        
        # Save button
        self.save_btn = tk.Button(
            self.root, 
            text="Save", 
            width=19, 
            height=2, 
            font="arial 12 bold", 
            bg="lightgreen", 
            command=self.save_student
        )
        self.save_btn.place(x=1000, y=450)
        
        # Reset button
        reset_btn = tk.Button(
            self.root, 
            text="Reset", 
            width=19, 
            height=2, 
            font="arial 12 bold", 
            bg="lightpink", 
            command=self.clear_form
        )
        reset_btn.place(x=1000, y=530)
        
        # Exit button
        exit_btn = tk.Button(
            self.root, 
            text="Exit", 
            width=19, 
            height=2, 
            font="arial 12 bold", 
            bg="grey", 
            command=self.exit_application
        )
        exit_btn.place(x=1000, y=610)
        
    def setup_layout(self):
        """Setup the final layout"""
        pass  # Layout is handled by individual widget placement
        
    def set_gender(self):
        """Set gender based on radio button selection"""
        value = self.gender_var.get()
        if value == 1:
            self.gender = "Male"
        else:
            self.gender = "Female"
            
    def upload_image(self):
        """Handle image upload"""
        filename = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Select Image file",
            filetypes=(
                ("JPG File", "*.jpg"),
                ("PNG File", "*.png"),
                ("All File", "*.*")
            )
        )
        
        if filename:
            try:
                self.current_image = Image.open(filename)
                resized_img = self.current_image.resize((190, 190))
                photo = ImageTk.PhotoImage(resized_img)
                self.image_label.config(image=photo)
                self.image_label.image = photo
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {e}")
                
    def get_student_data(self):
        """Collect all form data into a dictionary"""
        return {
            'registration': self.registration_var.get(),
            'name': self.name_var.get(),
            'class': self.class_var.get(),
            'gender': self.gender,
            'dob': self.dob_var.get(),
            'registration_date': self.registration_date_var.get(),
            'religion': self.religion_var.get(),
            'skill': self.skill_var.get(),
            'father_name': self.father_name_var.get(),
            'mother_name': self.mother_name_var.get(),
            'father_occupation': self.father_occupation_var.get(),
            'mother_occupation': self.mother_occupation_var.get()
        }
        
    def save_student(self):
        """Save student data"""
        if not self.gender:
            messagebox.showerror("ERROR!", "Select Gender!")
            return
            
        student_data = self.get_student_data()
        
        # Validate data
        is_valid, message = validate_student_data(student_data)
        if not is_valid:
            messagebox.showerror("ERROR!", message)
            return
            
        # Save to database
        if self.db.save_student(student_data):
            # Save profile image if available
            if self.current_image:
                save_profile_image(self.current_image, student_data['registration'])
                
            messagebox.showinfo("INFO", "Data entered Successfully!")
            self.clear_form()
        else:
            messagebox.showerror("ERROR!", "Failed to save student data!")
            
    def search_student(self):
        """Search for a student by registration number"""
        search_text = self.search_var.get()
        if not search_text:
            messagebox.showerror("ERROR!", "Please enter a registration number!")
            return
            
        student_data = self.db.search_student(search_text)
        if student_data:
            self.populate_form(student_data)
            self.save_btn.config(state='disabled')
        else:
            messagebox.showerror("INVALID!!", "Invalid Registration Number!")
            
    def populate_form(self, student_data):
        """Populate form with student data"""
        self.registration_var.set(student_data['registration'])
        self.name_var.set(student_data['name'])
        self.class_var.set(student_data['class'])
        self.dob_var.set(student_data['dob'])
        self.religion_var.set(student_data['religion'])
        self.skill_var.set(student_data['skill'])
        self.father_name_var.set(student_data['father_name'])
        self.mother_name_var.set(student_data['mother_name'])
        self.father_occupation_var.set(student_data['father_occupation'])
        self.mother_occupation_var.set(student_data['mother_occupation'])
        
        # Set gender
        if student_data['gender'] == 'Female':
            self.gender_var.set(2)
        else:
            self.gender_var.set(1)
        self.set_gender()
        
        # Load profile image
        profile_image = load_profile_image(student_data['registration'])
        if profile_image:
            self.current_image = profile_image
            resized_img = profile_image.resize((190, 190))
            photo = ImageTk.PhotoImage(resized_img)
            self.image_label.config(image=photo)
            self.image_label.image = photo
            
    def update_student(self):
        """Update existing student data"""
        if not self.gender:
            messagebox.showerror("ERROR!", "Select Gender!")
            return
            
        student_data = self.get_student_data()
        
        # Validate data
        is_valid, message = validate_student_data(student_data)
        if not is_valid:
            messagebox.showerror("ERROR!", message)
            return
            
        # Update in database
        if self.db.update_student(student_data):
            # Update profile image if available
            if self.current_image:
                save_profile_image(self.current_image, student_data['registration'])
                
            messagebox.showinfo("UPDATED", "Data Updated Successfully!")
            self.clear_form()
        else:
            messagebox.showerror("ERROR!", "Failed to update student data!")
            
    def clear_form(self):
        """Clear all form fields"""
        self.name_var.set('')
        self.dob_var.set('')
        self.religion_var.set('')
        self.skill_var.set('')
        self.father_name_var.set('')
        self.mother_name_var.set('')
        self.father_occupation_var.set('')
        self.mother_occupation_var.set('')
        self.class_var.set("Select Class")
        self.gender_var.set(0)
        self.gender = None
        
        # Reset image
        self.current_image = None
        self.image_label.config(image='')
        
        # Reset registration number
        self.registration_var.set(self.db.get_next_registration_number())
        
        # Enable save button
        self.save_btn.config(state='normal')
        
    def exit_application(self):
        """Exit the application"""
        self.root.destroy()
        
    def run(self):
        """Start the application"""
        self.root.mainloop()
