#!/usr/bin/env python3
"""
Setup script for Student Registration System
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="student-registration-system",
    version="1.0.0",
    author="Arpit",
    author_email="sarpit0203@gmail.com",
    description="A comprehensive GUI-based student registration system built with Python and Tkinter",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/Arpit-0525/Student-registration.git",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Topic :: Education",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
        "Environment :: X11 Applications :: GTK",
    ],
    python_requires=">=3.7",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-cov>=2.0",
            "black>=21.0",
            "flake8>=3.8",
        ],
    },
    entry_points={
        "console_scripts": [
            "student-registration=main_new:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.txt", "*.md", "*.xlsx"],
    },
    keywords="student, registration, education, tkinter, gui, python",
    project_urls={
        "Bug Reports": "https://github.com/Arpit-0525/Student-registration/issues",
        "Source": "https://github.com/Arpit-0525/Student-registration.git",
        "Documentation": "https://github.com/Arpit-0525/Student-registration#readme",
    },
)
