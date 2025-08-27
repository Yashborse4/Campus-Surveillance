import tkinter as tk

# create the main window
window = tk.Tk()
window.title("Student Information Form")
window.attributes('-fullscreen', True)


# create a button to submit the form
submit_button = tk.Button(window, text="Submit")

# create labels for each field
first_name_label = tk.Label(window, text="First Name:", font=("Arial", 14))
middle_name_label = tk.Label(window, text="Middle Name:", font=("Arial", 14))
last_name_label = tk.Label(window, text="Last Name:", font=("Arial", 14))
department_year_label = tk.Label(window, text="Department and Year:", font=("Arial", 14))
division_label = tk.Label(window, text="Division:", font=("Arial", 14))
email_label = tk.Label(window, text="Email Address:", font=("Arial", 14))
address_label = tk.Label(window, text="Address:", font=("Arial", 14))
birthdate_label = tk.Label(window, text="Date of Birth (dd/mm/yyyy):", font=("Arial", 14))
mobile_number_label = tk.Label(window, text="Mobile Number:", font=("Arial", 14))
gender_label = tk.Label(window, text="Gender:", font=("Arial", 14))
father_name_label = tk.Label(window, text="Father's Name:", font=("Arial", 14))
mother_name_label = tk.Label(window, text="Mother's Name:", font=("Arial", 14))
parent_contact_label = tk.Label(window, text="Parent's Contact Number:", font=("Arial", 14))
blood_group_label = tk.Label(window, text="Blood Group:", font=("Arial", 14))

# create input fields
first_name_entry = tk.Entry(window, font=("Arial", 14))
middle_name_entry = tk.Entry(window, font=("Arial", 14))
last_name_entry = tk.Entry(window, font=("Arial", 14))
department_year_entry = tk.Entry(window, font=("Arial", 14))
division_entry = tk.Entry(window, font=("Arial", 14))
email_entry = tk.Entry(window, font=("Arial", 14))
address_entry = tk.Entry(window, font=("Arial", 14))
birthdate_entry = tk.Entry(window, font=("Arial", 14))
mobile_number_entry = tk.Entry(window, font=("Arial", 14))
gender_entry = tk.Entry(window, font=("Arial", 14))
father_name_entry = tk.Entry(window, font=("Arial", 14))
mother_name_entry = tk.Entry(window, font=("Arial", 14))
parent_contact_entry = tk.Entry(window, font=("Arial", 14))
blood_group_entry = tk.Entry(window, font=("Arial", 14))

# create a button to submit the form
submit_button = tk.Button(window, text="Submit", font=("Arial", 14), bg="#007FFF", fg="white", width=20, height=2)

# arrange the labels, input fields, and button in a grid
first_name_label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
first_name_entry.grid(row=0, column=1, padx=10, pady=10)
middle_name_label.grid(row=1, column=0, padx=10, pady=10, sticky="w")
middle_name_entry.grid(row=1, column=1, padx=10, pady=10)
last_name_label.grid(row=2, column=0, padx=10, pady=10, sticky="w")
last_name_entry.grid(row=2, column=1, padx=10, pady=10)
department_year_entry.grid(row=2, column=2, padx=10, pady=10)
division_entry.grid(row=3, column=2, padx=10, pady=10)
email_entry.grid(row=3, column=3, padx=10, pady=10)
address_entry.grid(row=3, column=3, padx=10, pady=10)
birthdate_entry.grid(row=4, column=3, padx=10, pady=10)
mobile_number_entry.grid(row=5, column=3, padx=10, pady=10)
gender_entry.grid(row=6, column =3, padx=10, pady=10)
father_name_entry.grid(row=7, column=3, padx=10, pady=10)
mother_name_entry.grid(row=8, column=3, padx=10, pady=10)
parent_contact_entry.grid(row=9, column=2, padx=10, pady=10)
blood_group_entry.grid(row=10, column=2, padx=10, pady=10)
window.mainloop()
