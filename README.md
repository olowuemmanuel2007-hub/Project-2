# Student Grade Calculator 🎓

This is a multi-functional Python command-line utility I built to handle everyday classroom calculations. 

Instead of just doing one specific math problem, I designed this as an interactive hub. It uses a continuous loop to keep the main menu open, allowing you to jump between different grading tools—like averaging scores, checking pass/fail thresholds, or calculating GPA points—without having to restart the program every time.

# What it does
* Course Grade Averaging: Takes a set number of assignments, calculates the average, and automatically assigns standard letter grades (A-F) with custom feedback.
* Dynamic Grading: Lets you continuously input an unlimited number of assignment scores until you type "no", and then instantly calculates the total average.
* Pass/Fail Checker: Compares a student's score against a custom passing threshold and calculates exactly how many points they were short if they failed.
* GPA Converter: Quickly translates standard letter grades into a 4.0 scale GPA value.
* Comparison Tool: Takes scores from two different students, compares them, and tells you exactly who scored higher and by how much.

# How to run it locally
If you want to test out the different grading tools on your own machine, clone the repository and run the Python file.

Using your terminal (assuming you save the file as `grade_calculator.py`):
```bash
python grade_calculator.py
