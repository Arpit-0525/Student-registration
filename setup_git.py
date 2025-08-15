#!/usr/bin/env python3
"""
Git Setup Script for Student Registration System
This script helps you initialize your Git repository with the correct information
"""

import os
import subprocess
import sys

def run_command(command, description):
    """Run a git command and handle errors"""
    try:
        print(f"🔄 {description}...")
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error {description}: {e}")
        print(f"Command output: {e.stderr}")
        return False

def main():
    """Main setup function"""
    print("=" * 60)
    print("🚀 Git Repository Setup for Student Registration System")
    print("=" * 60)
    
    # Check if git is installed
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        print("✅ Git is installed")
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ Git is not installed. Please install Git first.")
        print("Download from: https://git-scm.com/downloads")
        return
    
    # Check if we're in the right directory
    if not os.path.exists("main.py") or not os.path.exists("main_new.py"):
        print("❌ Please run this script from the project root directory")
        return
    
    print("\n📁 Current directory:", os.getcwd())
    print("📋 Project files found:")
    
    project_files = [
        "main.py", "main_new.py", "config.py", "database.py", 
        "gui.py", "utils.py", "README.md", "requirements.txt"
    ]
    
    for file in project_files:
        if os.path.exists(file):
            print(f"   ✅ {file}")
        else:
            print(f"   ❌ {file} (missing)")
    
    print("\n🔧 Setting up Git repository...")
    
    # Initialize git repository
    if not run_command("git init", "Initializing Git repository"):
        return
    
    # Add all files
    if not run_command("git add .", "Adding all project files"):
        return
    
    # Initial commit
    if not run_command('git commit -m "Initial commit: Student Registration System - Modular Architecture"', "Creating initial commit"):
        return
    
    # Set main branch
    if not run_command("git branch -M main", "Setting main branch"):
        return
    
    # Add remote origin
    remote_url = "https://github.com/Arpit-0525/Student-registration.git"
    if not run_command(f'git remote add origin {remote_url}', f"Adding remote origin: {remote_url}"):
        return
    
    print("\n🎉 Git repository setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Create a new repository on GitHub:")
    print(f"   URL: {remote_url}")
    print("   Name: Student-registration")
    print("   Description: A comprehensive GUI-based student registration system")
    print("   Make it Public")
    
    print("\n2. Push your code to GitHub:")
    print("   git push -u origin main")
    
    print("\n3. Add topics to your GitHub repository:")
    print("   - python")
    print("   - tkinter") 
    print("   - student-management")
    print("   - education")
    print("   - gui-application")
    
    print("\n4. Test your application:")
    print("   python test_app.py")
    print("   python main_new.py")
    
    print("\n" + "=" * 60)
    print("🎊 Your Student Registration System is ready for GitHub!")
    print("=" * 60)

if __name__ == "__main__":
    main()
