import tkinter as tk 
from tkinter import ttk, messagebox 
import os
import csv 

class StudentRecordsApp:
    def __init__(self, root): # Creating main application window
        self.root = root 
        self.root.title("Student Records Manager")
        self.root.geometry("900x600")
        self.root.minsize(750, 500)
        self.root.configure(bg="#f4f6f9")

        self.next_student_id = 1 # Initializing the student ID counter
        self.editing_student_id = None # Tracking the student currently being edited (if any)
        
        # Searching and Sorting settings
        self.search_active = False  
        self.sort_reverse = {} 

        # Storing student rows temporarily hidden by search
        self.hidden_student_rows = []
        
        # Defining the path for the CSV file to store student records
        self.data_folder = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), 
            "Data"
        )
        self.csv_file_path = os.path.join(
            self.data_folder, 
            "Student_record.csv"
        )

        self.create_registration_form() # Creating the registration form
        self.create_student_table() # Creating the student records table
        self.create_csv_file() # Creating the CSV file if it doesn't exist
        self.load_students() # Loading existing student records from the CSV file

    def create_registration_form(self): 
        # Form Header
        form_label = ttk.Label(
            self.root,
            text="Student Registration Form",
            font=("Helvetica", 16, "bold"),
        )
        form_label.pack(pady=10)

        # Creating Student Name field
        name_label = ttk.Label(self.root, text="Student Name")
        name_label.pack()

        self.name_entry = ttk.Entry(self.root, width=40)
        self.name_entry.pack(pady=5)

        # Creating Course field 
        course_label = ttk.Label(self.root, text="Course")
        course_label.pack()

        self.course_entry = ttk.Entry(self.root, width=40)
        self.course_entry.pack(pady=5)

        # Creating Grade field
        grade_label = ttk.Label(self.root, text="Grade")
        grade_label.pack()

        self.grade_entry = ttk.Entry(self.root, width=40)
        self.grade_entry.pack(pady=5)

        # Creating search area
        search_frame = ttk.Frame(self.root)
        search_frame.pack(pady=10)

        search_label = ttk.Label(
            search_frame,
            text="Search"
        )
        search_label.pack(side="left", padx=5)

        self.search_entry = ttk.Entry(
            search_frame,
            width=30
        )
        self.search_entry.pack(side="left", padx=5)

        search_button = ttk.Button(
            search_frame,
            text="Search",
            command=self.search_student
        )
        search_button.pack(side="left", padx=5)

        clear_search_button = ttk.Button(
            search_frame,
            text="Clear Search",
            command=self.clear_search
        )
        clear_search_button.pack(side="left", padx=5)

        # Creating a button holding frame for better layout
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=20)

        # Creating Add Student button
        self.add_button = ttk.Button(
            button_frame,
            text ="Add Student",
            command=self.add_student
        )
        self.add_button.pack(side="left", padx=5)

        # Creating Edit Student button
        self.edit_button = ttk.Button(
            button_frame,
            text="Edit Student",
            command=self.edit_student
        )
        self.edit_button.pack(side="left", padx=5)

        # Creating Delete Student button
        self.delete_button = ttk.Button(
            button_frame,
            text="Delete Student",
            command=self.delete_student
        )
        self.delete_button.pack(side="left", padx=5)

        # Creating Save Changes button for editing student records
        self.save_button = ttk.Button(
            button_frame,
            text="Save Changes",
            command=self.save_changes
        )

        # Creating Cancel Edit button to cancel the editing process
        self.cancel_button = ttk.Button(
            button_frame,
            text="Cancel Edit",
            command=self.cancel_edit
        )

    def create_student_table(self):
        # Creating table columns
        columns = (
            "student_id",
            "name",
            "course",
            "grade",
            "letter_grade"
        )

        # Creating the Treeview table for displaying student records
        self.student_table = ttk.Treeview(
            self.root,
            columns=columns,
            show="headings",
            selectmode="extended"
        )

        # Set the headings for each column and enable sorting
        self.student_table.heading(
            "student_id",
            text="Student ID",
            command=lambda: self.sort_students("student_id")
        )
        self.student_table.heading(
            "name",
            text="Name",
            command=lambda: self.sort_students("name")
        )
        self.student_table.heading(
            "course", 
            text="Course",
            command=lambda: self.sort_students("course")
        )
        self.student_table.heading(
            "grade", 
            text="Grade",
            command=lambda: self.sort_students("grade")
        )
        self.student_table.heading(
            "letter_grade", 
            text="Letter Grade",
            command=lambda: self.sort_students("letter_grade")
        )

        # Set the column widths
        self.student_table.column("student_id", width=100)
        self.student_table.column("name", width=180)
        self.student_table.column("course", width=180)
        self.student_table.column("grade", width=100)
        self.student_table.column("letter_grade", width=120)

        # Displaying the table in the application window
        self.student_table.pack(fill="both", expand=True, padx=20, pady=10)

    def add_student(self):
        # Preventing the addition of a new student if currently editing another student records
        if self.editing_student_id is not None:
            messagebox.showwarning(
                "Editing in Progress",
                "Please save or cancel the current edit before adding a new student."
            )
            return

        # Get the input values from the form using .get() and removing unnecessary space with .strip()
        student_name = self.name_entry.get().strip()
        course = self.course_entry.get().strip()
        grade_input = self.grade_entry.get().strip()

        # Check if all fields are filled
        if not student_name or not course or not grade_input:
            messagebox.showerror(
                "Input Error", 
                "Please complete all fields."
                )
            return

        # Validating the grade input to ensure it's a number
        try:
            grade = float(grade_input)
        except ValueError:
            messagebox.showerror(
                "Invalid Grade",
                "Please enter a valid numeric grade."
            )
            return

        # Confirming that the grade is between 0 and 100
        if not 0 <= grade <= 100:
            messagebox.showerror(
                "Invalid Grade",
                "Grade must be between 0 and 100."
            )
            return

        # Generating a unique student ID
        student_id = f"DON{self.next_student_id:03d}"


        # Calculating the letter grade based on the numeric grade
        letter_grade = self.calculate_letter_grade(grade)

        # Inserting the new student record into the table
        row_id =self.student_table.insert(
            "",
            "end",
            values=(
                student_id,
                student_name,
                course,
                f"{grade:g}",
                letter_grade
            )
        )

        # Saving the new student record to the CSV file
        if not self.save_students():
            self.student_table.delete(row_id)
            return

        # Incrementing the student ID counter for the next student
        self.next_student_id += 1

        # Clearing the input fields after adding the student
        self.name_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)

        # Displaying a success message to the user
        messagebox.showinfo(
            "Success",
            f" {student_name} has been added successfully registered and added to the database!"
        )

    def edit_student(self):
        # Getting the selected student record from the table
        selected_students = self.student_table.selection()

        if len(selected_students) == 0:
            messagebox.showwarning(
                "No Selection",
                "Please select a student record to edit."
            )
            return

        # Only allowing one student record to be edited at a time
        if len(selected_students) > 1:
            messagebox.showwarning(
                "Multiple Selection",
                "Please select only one student record to edit."
            )
            return

        # Identifying the selected student record for editing
        self.editing_student_id = selected_students[0]

        student_details = self.student_table.item(
            self.editing_student_id,
              "values"
              )

        # Loading the selected student details into the input fields for editing
        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, student_details[1])

        self.course_entry.delete(0, tk.END)
        self.course_entry.insert(0, student_details[2])

        self.grade_entry.delete(0, tk.END)
        self.grade_entry.insert(0, student_details[3])

        # Hiding the Add Student button and showing the Save Changes and Cancel Edit buttons
        self.add_button.pack_forget()
        self.edit_button.pack_forget()
        self.delete_button.pack_forget()

        # Showing the Save Changes and Cancel Edit buttons for editing
        self.save_button.pack(side="left", padx=5)
        self.cancel_button.pack(side="left", padx=5)

    def save_changes(self):
        if self.editing_student_id is None:
            return

        # Getting updated information
        student_name = self.name_entry.get().strip()
        course = self.course_entry.get().strip()
        grade_input = self.grade_entry.get().strip()

        # Checking required fields 
        if not student_name or not course or not grade_input:
            messagebox.showerror(
                "Input Error",
                "Please compelete all fields!"
            
            )
            return

        # Validating numerical grade 
        try:
            grade = float(grade_input)
        except ValueError:
            messagebox.showerror(
                "Invalid Grade",
                "Please enter a valid numeric grade."
            )
            return

        # Confirming that the grade is between 0 and 100
        if not 0 <= grade <= 100:
            messagebox.showerror(
                "Invalid Grade",
                "Grade must be between 0 and 100."
            )
            return

        # Keeping original values in case saving fails
        old_values = self.student_table.item(
            self.editing_student_id, 
            "values"
        )

        # Calculating updated letter grade based on the new numeric grade
        letter_grade = self.calculate_letter_grade(grade)

        # Updating the student record in the table with new values
        self.student_table.item(
            self.editing_student_id,
            values=(
                old_values[0],  # Student ID remains unchanged
                student_name,
                course,
                f"{grade:g}",
                letter_grade
            )
        )

        # Saving the updated student record to the CSV file
        if not self.save_students():
            self.student_table.item(
                self.editing_student_id,
                values=old_values
            )
            return

        # Exiting edit mode 
        self.editing_student_id = None

        # Clearing the input fields after saving changes
        self.name_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)

        # Restoring the normal buttons and hiding the Save Changes and Cancel Edit buttons
        self.save_button.pack_forget()
        self.cancel_button.pack_forget()

        self.add_button.pack(side="left", padx=5)
        self.edit_button.pack(side="left", padx=5)
        self.delete_button.pack(side="left", padx=5)

        messagebox.showinfo(
            "Success",
            f"Student record has been updated successfully!"
        )

    def cancel_edit(self):
        # Exiting edit mode without saving changes
        self.editing_student_id = None

        # Clearing the input fields
        self.name_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)

        # Hiding the Save Changes and Cancel Edit buttons
        self.save_button.pack_forget()
        self.cancel_button.pack_forget()

        # Restoring the normal buttons for adding, editing, and deleting students
        self.add_button.pack(side="left", padx=5)
        self.edit_button.pack(side="left", padx=5)
        self.delete_button.pack(side="left", padx=5)

    def delete_student(self):
        # Getting the selected student records from the table
        selected_students = self.student_table.selection()

        if len(selected_students) == 0:
            messagebox.showwarning(
                "No Selection",
                "Please select at least one student record to delete."
            )
            return

        # Confirming deletion with the user
        confirm = messagebox.askyesno(
            "Confirm Deletion",
            f"Are you sure you want to delete " 
            f"{len(selected_students)} student record(s)?"
        )

        if not confirm:
            return

        # Storing selected records before deletion in case saving fails
        deleted_records = []

        for student_id in selected_students:
            values = self.student_table.item(
                student_id,
                  "values"
            )
            deleted_records.append((student_id, values))
            

        # Deleting the selected student records from the table
        for student_id, values in deleted_records:
            self.student_table.delete(student_id)

        # Saving the updated student records to the CSV file
        if not self.save_students():

           # Restoring deleted records if saving fails
            for student_id, values in deleted_records:
                self.student_table.insert(
                    "",
                    "end",
                    iid=student_id,
                    values=values
                )
            return

        # Clearing the input fields after deletion
        self.name_entry.delete(0, tk.END)
        self.course_entry.delete(0, tk.END)
        self.grade_entry.delete(0, tk.END)

        messagebox.showinfo(
            "Success",
            "Selected student record(s) have been deleted successfully!"
        )

    def search_student(self):
        # Prevent searching while editing a record
        if self.editing_student_id is not None:
            messagebox.showwarning(
                "Editing in Progress",
                "Please save or cancel the current edit first."
            )
            return
        search_term = self.search_entry.get().strip().lower()

        # Restore all records if the search field is empty
        if not search_term:
            self.clear_search()
            return

        # Getting all records, including previously hidden records
        all_rows = (
            list(self.student_table.get_children()) 
            + self.hidden_student_rows
        )
        for row_id in all_rows:
            values = self.student_table.item(row_id, "values")

            # Searching across all student details
            record_text = " ".join(str(value) for value in values).lower()

            if search_term in record_text:
                # Displaying matching records
                if row_id in self.hidden_student_rows:
                    self.student_table.reattach(row_id, "", "end")
                    self.hidden_student_rows.remove(row_id)
            else:
                # Temporarily hiding non-matching records
                if row_id not in self.hidden_student_rows:
                    self.student_table.detach(row_id)
                    self.hidden_student_rows.append(row_id)

        self.search_active = True

        # Preventing record changes while displaying search results
        self.add_button.config(state="disabled")
        self.edit_button.config(state="disabled")
        self.delete_button.config(state="disabled")

    def clear_search(self):
        # Restoring all hidden records
        for row_id in self.hidden_student_rows:
            self.student_table.reattach(row_id, "", "end")

        self.hidden_student_rows.clear()

        # Clearing the search field 
        self.search_entry.delete(0, tk.END)

        self.search_active = False 

        # Enabling normal buttons 
        self.add_button.config(state="normal")
        self.edit_button.config(state="normal")
        self.delete_button.config(state="normal")

    def sort_students(self, column):
        # Getting all visible and hidden records
        visible_rows = list(self.student_table.get_children())
        hidden_rows = self.hidden_student_rows.copy()
        all_rows = visible_rows + hidden_rows

        # Getting the position of the selected column
        column_index = self.student_table["columns"].index(column)
        
        # Determining the sorting order (ascending or descending)
        reverse = self.sort_reverse.get(column, False)

        # Sorting numerical grades as numbers
        if column == "grade":
            sorted_rows = sorted(
                all_rows,
                key=lambda row: float(
                    self.student_table.item(row, "values")[column_index]
                ),
                reverse=reverse
            )
        else: 
            sorted_rows = sorted(
                all_rows,
                key=lambda row: str(
                    self.student_table.item(row, "values")[column_index]
                ),
                reverse=reverse
            )

        # Rearranging the records in the table based on the sorted order
        for row_id in sorted_rows:
            self.student_table.move(row_id, "", "end")

        # Hiding records that were previously filtered out 
        for row_id in sorted_rows:
            if row_id in hidden_rows:
                self.student_table.detach(row_id)

        # Reversing the sorting order for the next click on the same column
        self.sort_reverse[column] = not reverse




    def calculate_letter_grade(self, grade):
        # Determining the letter grade based on the numeric grade
        if grade >= 70:
            return "A"
        elif grade >= 60:
            return "B"
        elif grade >= 50:
            return "C"
        elif grade >= 45:
            return "D"
        elif grade >= 40:
            return "E"
        else:
            return "F"

    def create_csv_file(self):
        # Creating the Data folder if it doesn't exist
        os.makedirs(self.data_folder, exist_ok=True)

        # Creating the CSV file with headers if it doesn't exist
        if not os.path.exists(self.csv_file_path):
            with open(
                self.csv_file_path,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)
                writer.writerow([
                    "Student ID",
                    "Name",
                    "Course",
                    "Grade",
                    "Letter Grade"
                ])

    def save_students(self):
        try:
            # Saving all student records from the table to the CSV file
            students= self.student_table.get_children()

            with open(
                self.csv_file_path,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)
                writer.writerow([
                    "Student ID",
                    "Name",
                    "Course",
                    "Grade",
                    "Letter Grade"
                ])

                # Writing each student record to the CSV file
                for student in students:
                    writer.writerow(
                        self.student_table.item(student, "values")
                    )
            return True
        except (OSError, csv.Error) as error:
            messagebox.showerror(
                "Saving Error",
                f"Could not save student records:\n{error}"
            )
            return False

    def load_students(self):

        try:
            with open(
                self.csv_file_path,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                # Checking if the csv contains the required columns
                required_columns = {
                    "Student ID",
                    "Name",
                    "Course",
                    "Grade",
                    "Letter Grade"
                }
                if not required_columns.issubset(reader.fieldnames or []):
                    raise ValueError("CSV file is missing required columns.")

                # Loading each student record from the CSV file into the table
                for student in reader:

                    student_id = student["Student ID"]
                    name = student["Name"]
                    course = student["Course"]
                    grade = student["Grade"]
                    letter_grade = student["Letter Grade"]

                    # Displaying the student record in the table
                    self.student_table.insert(
                        "",
                        "end",
                        values=(
                            student_id,
                            name,
                            course,
                            grade,
                            letter_grade
                        )
                    )

                    # Finding the highest student ID to set the next_student_id counter correctly
                    if student_id.startswith("DON"):
                        try:
                            id_number = int(student_id[3:])
                            self.next_student_id = max(
                                self.next_student_id, 
                                id_number + 1
                            )
                        except ValueError:
                            continue

        except (OSError, csv.Error, ValueError, TypeError, KeyError) as error:
            messagebox.showerror(
                "Loading Error",
                f"Could not load student records:\n{error}"
            )



# The main function to run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentRecordsApp(root)
    root.mainloop()