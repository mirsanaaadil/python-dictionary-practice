Task 1: Grade Calculator
A script that takes a numerical input (0-100) and assigns a letter grade. It includes validation to ensure marks are not negative or above 100.

Key Concept: if-elif-else conditional branching.

Grades: A (90+), B (75+), C (50+), or Failed.

Task 2: Student Marks Analytics
Processes a dictionary of student names and their scores to find statistical insights.

Features:

Identifies the student with the Highest score.

Identifies the student with the Lowest score.

Calculates the Average mark for the entire group.

Logic: Uses a for loop to iterate through dictionary keys and values manually.

Task 3: Secure Login System
A simple security gate that requires a username and password to proceed.

Security Features:

Hardcoded credentials (mirsana / 1234).

3-Attempt Limit: Uses a while loop to track attempts; the program terminates or breaks on success.

Task 4: Functional Calculator
A mathematical tool built using modular functions for clean code.

Operations: Addition, Subtraction, Multiplication, and Division.

Safety: Includes a specific check in the divide function to prevent ZeroDivisionError.

Usage: Enter the numbers first, then type the name of the operation (e.g., "addition").

Task 5: CLI Contact Manager
A persistent Command Line Interface (CLI) tool to manage a phonebook.

Functionality:

Add: Save a new name and number to a dictionary.

Search: Retrieve a number by entering a name.

Delete: Remove a contact from the list.

View: Display all saved contacts using f-string formatting.

Control Flow: Runs on an infinite while True loop until the user selects the "Exit" option.

How to Run
Ensure you have Python 3.x installed.

Copy the code for the specific task into a .py file (e.g., contacts.py).

Run the file using your terminal:

Bash
python name_of_file.py

itHub Workflow: 

  create New Repository Name: python-dictionary-practice in GitHub.com 
    git init — Starts tracking your files.
    git remote add origin <url> — Connects your computer to GitHub.
    Save Your Work (Commit):
    git add . — Picks up all your files (api, utils, main).
    git commit -m "message" — Saves the files with a note.
    Push to GitHub:
    git push -u origin  — Sends branch to cloud.
    Finish with a Pull Request:
    
    