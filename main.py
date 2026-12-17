import sqlite3
import pandas as pd

#Terminal Interface
print("==============================================")
print("     Drone Operations Management System      ")
print(" ")
print("Options:")
print("1. View All")
print("2. Search For Jobs")
print("3. Add Jobs")
print("4. Update Job Information")
print("5. Delete Jobs")
print(" ")
print("==============================================")

#view option for view all
pd.set_option("display.max_rows",100)

#sqlite3 connection
con = sqlite3.connect(r"sql_capstone_project/drone_operations.db")
cur = con.cursor()

#view all function
def view_all():
    query = pd.read_sql_query("SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name " \
    "FROM clients as c " \
    "JOIN jobs as j " \
    "ON c.client_id = j.client_id " \
    "JOIN services as s " \
    "ON s.service_id = j.service_id",con)
    return print(query)

#search by job function
def search_by_job_id(search_query):
    row_count = pd.read_sql_query("SELECT COUNT(*) FROM jobs",con).iloc[0,0]
    if job_id > row_count:
        print("No Job Number With That ID")
    else:
        query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
            FROM clients as c
            JOIN jobs as j
            ON c.client_id = j.client_id
            JOIN services as s
            ON s.service_id = j.service_id
            WHERE j.job_id = ?""", search_query).fetchall()
        print(query)
        return query

#search by client name
def search_by_client_name(search_by_client_query):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE c.first_name = ?  AND c.last_name = ?""", search_by_client_query).fetchall()
    if not query:
        print("No Matching Client Name")
    else:
        print(query)
    return query

#search by company name
def search_by_company_name(search_by_company_name_query):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE c.company = ?""", search_by_company_name_query).fetchall()
    if not query:
        print("No Matching Client Name")
    else:
        print(query)
    return query

#search by date 
#not finished

def search_by_date(search_by_date_query):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE j.date = ?""", search_by_date_query).fetchall()
    if not query:
        print("No Matching Dates")
    else:
        print(query)
    return query

months = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}

#search by email address
def search_by_email(search_by_email):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE c.email_address = ?""", search_by_email).fetchall()
    if not query:
        print("No Matching Email")
    else:
        print(query)
    return query

#location
def search_by_location(search_by_location):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE j.location = ?""", search_by_location).fetchall()
    if not query:
        print("No Matching Location")
    else:
        print(query)
    return query

# status
def search_by_status(search_by_status):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE j.status = ?""", search_by_status).fetchall()
    if not query:
        print("No Matching Status")
    else:
        print(query)
    return query

# priority
def search_by_priority(search_by_priority):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE j.priority = ?""", search_by_priority).fetchall()
    if not query:
        print("No Matching Priority")
    else:
        print(query)
    return query

# quoted amount is within

def search_by_value_between(search_by_value_between):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE j.quoted_amount BETWEEN ? AND ?""", search_by_value_between).fetchall()
    if not query:
        print("No Matching Status")
    else:
        print(query)
    return query

#print("Enter Lower and Higher Number for Range of price")
#lower_number = float(input('Enter Lower Number: '))
#higher_number = float(input('Enter High Number: '))
#search_by_value_between(search_by_value_between = (lower_number, higher_number))

#quote is more than
def search_by_value_greater(search_by_value_greater):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE j.quoted_amount >= ?""", search_by_value_greater).fetchall()
    if not query:
        print("No Matching Status")
    else:
        print(query)
    return query

#value = float(input('Enter a Number: '))
#search_by_value_greater(search_by_value_greater = (value,))

#quote is less than
def search_by_value_less(search_by_value_less):
    query = cur.execute("""SELECT c.client_id, c.first_name, c.last_name, c.email_address, c.company, j.job_id, j.date, j.location, j.status, j.priority, j.quoted_amount, j.days_taken_for_delivery, s.service_id, s.service_name
                        FROM clients as c
                        JOIN jobs as j
                        ON c.client_id = j.client_id
                        JOIN services as s
                        ON s.service_id = j.service_id
                        WHERE j.quoted_amount <= ?""", search_by_value_less).fetchall()
    if not query:
        print("No Matching Status")
    else:
        print(query)
    return query

#value = float(input('Enter a Number: '))
#search_by_value_less(search_by_value_less = (value,))

while True:
    option = int(input("Select an Option: "))
    if option == 1:
        view_all()
    elif option == 2:
        print("Search By Options:")
        print("1. Job ID")
        print("2. Client Name")
        print("3. Company Name")
        print("4. Date")
        print("5. Email")
        print("6. Location")
        print("7. Status")
        print("8. Priority")
        print("9. Quoted_amounts")

        search_option = int(input("Select an Option to Search By: "))

        if search_option == 1:
            job_id = int(input('Search By Job ID: '))
            search_by_job_id(search_query = ((job_id),))

        elif search_option == 2:
            first_name = str(input('Enter Client First Name: ').strip().capitalize())
            last_name = str(input('Enter Client Last Name: ').strip().capitalize())
            search_by_client_name(search_by_client_query = ((first_name),(last_name),))

        elif search_option == 3:
            company_name = str(input('Enter Company Name: ').strip().title())
            search_by_company_name(search_by_company_name_query = (company_name,))
        elif search_option == 4:
            day = int(input('Enter Day: '))
            month = input('Enter Month: ').strip().title()
            year = int(input('Enter Year: '))

            date = (f"{year}-{months[month]:02d}-{day:02d}")
            print(date)
            search_by_date(search_by_date_query = (date,))
        elif search_option == 5:
            email = str(input('Enter Email Address: '))
            search_by_email(search_by_email = (email,))
        elif search_option == 6:
            location = str(input('Enter Job Location: ')).title()
            search_by_location(search_by_location = (location,))
        elif search_option == 7:
            status = str(input('Enter Current Job Status: ')).lower()
            search_by_status(search_by_status = (status,))
        elif search_option == 8:
            priority = str(input('Enter Priority Level: ')).lower()
            search_by_priority(search_by_priority = (priority,))
        elif search_option == 9:
            print("In Progress")
        else:
            print("Option Not Available")
    else: 
        break


con.close()

