from datetime import datetime

import mysql.connector

def insert_student_record():
    # connect to the database
    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Yash@432005",
        database="studb"
    )


    first_name = input("Enter Your First Name: ")
    middle_name = input("Enter Your Middle Name: ")
    last_name = input("Enter Your Last Name: ")
    depyear = input("Enter Year and Department: ")
    division = input("Enter Your Division: ")
    email = input("Enter Your Email Address: ")
    address = input("Enter Your Full Address: ")
    birthdate = (input("Enter Your Birth DATE (yyyy-mm-dd) enter 0 if it is single value "))
    mobile_number = input("Enter Your Mobile Number: ")
    gender = input("Enter Your Gender: ")

    #
    # first_name = "Dhanaaj"
    # middle_name ="Rambhau"
    # last_name ="galande"
    # depyear ="TYCM"
    # division ="B"
    # email ="dhanu432005@gmail.com"
    # address ="Deola"
    # birthdate ="2002-10-2"
    # mobile_number =9403278466
    # gender ="Male"


    # birthdate_obj = datetime.datetime.strptime(birthdate, '%d/%m/%Y')

    # format the birthdate object as a string in the format YYYY-MM-DD
    # formatted_birthdate = birthdate_obj.strftime('%Y-%m-%d')
    # print(formatted_birthdate)

    # create a cursor to execute SQL queries
    cursor = db.cursor()

    try:
        sql = "INSERT INTO StudentDetail (First_Name, Middle_Name, Last_Name, Department_Year, Division, Email, Date_Of_Birth, Gender, Mobile_Number, Address)\
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"

        # create a tuple of values to insert
        values = (first_name, middle_name, last_name, depyear, division, email, birthdate, gender, mobile_number, address)

        # execute the query and insert the values into the database
        cursor.execute(sql, values)

        # commit the changes to the database
        db.commit()

        # print the number of rows that were affected
        print(cursor.rowcount, " inserted record Successfully.")
    except Exception as e:
        print("Error in the database Connectivity:", str(e))

    # close the cursor and database connection
    cursor.close()
    db.close()

insert_student_record()
