# Student Registration System

A comprehensive GUI-based student registration system built with Python and Tkinter. This application allows educational institutions to efficiently manage student records, including personal information, parent details, and profile pictures.

## 🚀 Features

- **Student Registration**: Add new students with comprehensive information
- **Student Search**: Find students by registration number
- **Data Update**: Modify existing student records
- **Profile Pictures**: Upload and manage student profile images
- **Excel Database**: Store all data in organized Excel spreadsheets
- **User-Friendly Interface**: Clean and intuitive GUI design
- **Data Validation**: Ensures all required fields are completed

## 📋 Student Information Captured

### Personal Details
- Registration Number (Auto-generated)
- Full Name
- Date of Birth
- Gender
- Class (1-12)
- Religion
- Skills

### Parent Information
- Father's Name and Occupation
- Mother's Name and Occupation

### System Data
- Registration Date (Auto-filled)
- Profile Picture

## 🛠️ Technology Stack

- **Python 3.7+**: Core programming language
- **Tkinter**: GUI framework
- **PIL (Pillow)**: Image processing
- **openpyxl**: Excel file operations
- **xlrd**: Excel file reading support

## 📁 Project Structure

```
student-registration/
├── main_new.py          # New modular main entry point
├── main.py              # Original monolithic file
├── config.py            # Configuration and constants
├── database.py          # Database operations (Excel)
├── gui.py              # User interface components
├── utils.py            # Utility functions
├── Student_data.xlsx   # Student database file
├── Student Images/     # Profile picture storage
├── requirements.txt    # Python dependencies
├── README.md          # Project documentation
└── .gitignore         # Git ignore file
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone https://github.com/Arpit-0525/Student-registration.git
cd student-registration
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
# Use the new modular version (recommended)
python main_new.py

# Or use the original version
python main.py
```

## 📦 Dependencies

The following packages are required to run the application:

```
tkinter          # Usually comes with Python
Pillow           # Image processing
openpyxl         # Excel file operations
xlrd             # Excel file reading
```

## 🎯 Usage Guide

### Adding a New Student
1. Launch the application
2. Fill in all required fields:
   - Student's personal information
   - Parent details
   - Select class from dropdown
   - Choose gender
3. Upload a profile picture (optional)
4. Click "Save" to store the record

### Searching for a Student
1. Enter the registration number in the search box
2. Click "Search"
3. Student information will populate the form
4. The save button will be disabled (use Update instead)

### Updating Student Information
1. Search for the student first
2. Modify the required fields
3. Click "Update" to save changes

### Resetting the Form
- Click "Reset" to clear all fields and start fresh

## 🔧 Configuration

The application can be customized by modifying `config.py`:

- **Colors**: Change the application's color scheme
- **File Paths**: Modify database and image storage locations
- **Class Options**: Add or remove available class levels
- **Contact Information**: Update the displayed email address

## 📊 Data Storage

- **Student Records**: Stored in `Student_data.xlsx`
- **Profile Pictures**: Saved in `Student Images/` folder
- **File Naming**: Images are named using registration numbers (e.g., `1.jpg`, `2.jpg`)

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed
   ```bash
   pip install -r requirements.txt
   ```

2. **Excel File Errors**: Check if `Student_data.xlsx` is not open in another application

3. **Image Upload Issues**: Ensure the image file is not corrupted and is in a supported format (JPG, PNG)

4. **Permission Errors**: Make sure the application has write permissions in the project directory

### Error Messages

- **"Select Gender!"**: Choose either Male or Female before saving
- **"Few Data is Missing!"**: Fill in all required fields
- **"Invalid Registration Number!"**: Enter a valid registration number for search

## 🤝 Contributing

We welcome contributions! Please feel free to submit issues, feature requests, or pull requests.

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Arpit**
- Email: sarpit0203@gmail.com
- GitHub: @Arpit-0525

## 🙏 Acknowledgments

- Python community for excellent documentation
- Tkinter developers for the GUI framework
- Open source contributors for the supporting libraries

## 📈 Future Enhancements

- [ ] Database migration to SQLite/MySQL
- [ ] User authentication and roles
- [ ] Report generation (PDF/Excel)
- [ ] Bulk import/export functionality
- [ ] Advanced search and filtering
- [ ] Data backup and recovery
- [ ] Multi-language support
- [ ] Dark/Light theme toggle

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Issues](https://github.com/Arpit-0525/Student-registration/issues) page
2. Create a new issue with detailed description
3. Contact the maintainer directly

---

**Note**: This is a modular rewrite of the original monolithic application. The original `main.py` is preserved for reference, while `main_new.py` provides the new modular structure.
