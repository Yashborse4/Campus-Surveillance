import mysql.connector


def exit_student_entry(name,exit_time):
    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Yash@432005",
        database="studb"
    )

    # create a cursor object
    cursor = db.cursor()

    # update row with exit time
    print(name)
    query = "UPDATE attendance SET Exit_Time = %s WHERE FullName = %s AND Exit_Time IS NULL"
    values = (exit_time, name)
    cursor.execute(query, values)
    db.commit()
    print("Exit Time Enter Successfully")

    # get number of rows affected by the update
    # rows_affected = cursor.rowcount

    # close the cursor and connection
    cursor.close()
    db.close()

    # return number of rows affected
    # return rows_affected


def insert_student_record( fullname, department_year, division, mobile_number,crrent_time):
    # connect to the database
    db = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="Yash@432005",
        database="studb"
    )

    # create a cursor to execute SQL queries
    cursor = db.cursor()

    # define the SQL query to insert a new record into the StudentTrack table
    print(crrent_time)
    try:
        sql = "INSERT INTO StudentTrack (Full_Name, Department_Year, Division, Mobile_Number,Entry_Time)\
         VALUES (%s, %s, %s,%s,%s)"

        # create a tuple of values to insert

        values = (fullname, department_year, division, mobile_number,crrent_time)

        # execute the query and insert the values into the database
        cursor.execute(sql, values)

        # commit the changes to the database
        db.commit()

        # print the number of rows that were affected
        print(cursor.rowcount, "  inserted record Successfully .")
    except:
        print("Error in the database Connectivity")
    # close the cursor and database connection
    cursor.close()
    db.close()
