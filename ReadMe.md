# Student Records Manager

Student Records Manager is a Python desktop app for entering student names, courses, and grades. It uses Tkinter for its interface and a CSV file to store records.

## Requirements

- Python 3 with Tkinter available

The app uses only Python's standard library; no additional packages are needed.

## Start the app

From the project directory, run:

```powershell
python Student.py
```

The app opens a window with a registration form and a table for student records.

## Register a student

Provide a student name, course, and numeric grade, then choose **Add Student**. Each field is required, and grades must be from 0 to 100.

The app assigns IDs beginning with `DON001` and calculates a letter grade according to these minimum scores:

| Minimum score | Letter grade |
| --- | --- |
| 70 | A |
| 60 | B |
| 50 | C |
| 45 | D |
| 40 | E |
| Below 40 | F |

## Find, sort, and manage records

- **Search:** Enter a search term and choose **Search** to find matching records. The search is case-insensitive and checks the student ID, name, course, numeric grade, and letter grade. Choose **Clear Search** to show all records again. While a search is active, adding, editing, and deleting are disabled.
- **Sort:** Choose a table column heading to sort by that column. Choose the same heading again to reverse the order. Grades are sorted numerically.
- **Edit:** Select one record and choose **Edit Student**. Update the form fields, then choose **Save Changes** to save or **Cancel Edit** to discard them. The letter grade is recalculated when you save.
- **Delete:** Select one or more records and choose **Delete Student**. Confirm the deletion to remove them.

## CSV data file

The app stores records in `Data/Student_record.csv`, in the project directory. The file uses this header:

```text
Student ID,Name,Course,Grade,Letter Grade
```

If the CSV file is missing, the app creates it with the required header. Adding, editing, or deleting a student saves the records in the table to the file. If an existing CSV does not contain the required columns, the app displays a loading error.
