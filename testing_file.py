#test file

import sqlite3
import initial_data
import pandas as pd

con = sqlite3.connect(":memory:")
cur = con.cursor()

cur.execute("PRAGMA foreign_keys = ON")

#Client Table
cur.execute("""CREATE TABLE IF NOT EXISTS clients (
client_id INTEGER PRIMARY KEY AUTOINCREMENT,
first_name TEXT NOT NULL,
last_name TEXT NOT NULL,
email_address TEXT UNIQUE NOT NULL,
company TEXT NOT NULL
)""")

#Service Table
cur.execute("""CREATE TABLE IF NOT EXISTS services (
service_id INTEGER PRIMARY KEY AUTOINCREMENT,
service_name TEXT UNIQUE NOT NULL,
standard_quote REAL NOT NULL,
average_amount_of_days_for_delivery INTEGER NOT NULL)""")

#Job Table
cur.execute("""CREATE TABLE IF NOT EXISTS jobs (
job_id INTEGER PRIMARY KEY AUTOINCREMENT,
client_id INTEGER NOT NULL,
service_id INTEGER NOT NULL,
date TEXT NOT NULL,
location TEXT NOT NULL,
status TEXT CHECK(status IN ('completed', 'in_progress','pending', 'cancelled')),
priority TEXT CHECK(priority IN ('urgent','high','medium','low')),
quoted_amount REAL CHECK(quoted_amount > 0),
days_taken_for_delivery INTEGER NOT NULL DEFAULT 0,

UNIQUE(client_id, service_id, date, location),

FOREIGN KEY (client_id) REFERENCES clients(client_id),
FOREIGN KEY (service_id) REFERENCES services(service_id)
)""")


#client data
cur.executemany("INSERT OR IGNORE INTO clients(first_name, last_name, email_address, company) VALUES (?,?,?,?)", initial_data.initial_client_data)

#service data
cur.executemany("INSERT OR IGNORE INTO services(service_name, standard_quote, average_amount_of_days_for_delivery) VALUES (?,?,?)", initial_data.offered_services)

#job data
cur.executemany("INSERT OR IGNORE INTO jobs(client_id,service_id, date, location, status, priority, quoted_amount, days_taken_for_delivery) VALUES (?,?,?,?,?,?,?,?)", initial_data.initial_job_data)

def add_service(insert_service_data):
    try:
        cur.execute("INSERT INTO services (service_name, standard_quote, average_amount_of_days_for_delivery) VALUES (?,?,?)", insert_service_data)
        con.commit()

        query = pd.read_sql_query("SELECT * FROM services",con)
        print(query.tail(1))
        print("Client Was Successfully Added To Database")
    except sqlite3.Error as e:
        print(f"Error was reacher: {e}")
        con.rollback()
try:
    service_name = str(input("Enter Service Name: ")).strip().title()
    standard_quote = float(input("Enter Standard Quote Value: "))
    average_days_for_delivery = float(input("Enter the Average Amount of Days For Delivery: "))

    add_service(insert_service_data = (service_name, standard_quote, average_days_for_delivery))
except ValueError as e:
    print(f'Value Error Occured at: {e}')



def add_client(insert_client_data):
    try:
        cur.execute("INSERT INTO clients (first_name, last_name, email_address, company) VALUES (?,?,?,?)", insert_client_data)
        con.commit()

        query = pd.read_sql_query("SELECT * FROM clients",con)
        print(query.tail(1))
        print("Client Was Successfully Added To Database")

    except sqlite3.Error as e:
        print(f"Error was reached: {e}")
        con.rollback()

first_name = str(input("Enter Your First Name: ")).strip().capitalize()
last_name = str(input("Enter Your Last Name: ")).strip().capitalize()
email_address = str(input("Enter Your Email Address: ")).strip().lower()
company = str(input("Enter Company Name: ")).strip().title()

add_client(insert_client_data = (first_name, last_name, email_address, company))




def add_job(insert_job_data):
    valid_client_id = pd.read_sql("SELECT client_id FROM clients ORDER BY client_id ASC",con)
    valid_client_id_max = valid_client_id.tail(1).iloc[0,0]

    valid_service_id = pd.read_sql("SELECT service_id FROM services ORDER BY service_id ASC",con)
    valid_service_id_max = valid_service_id.tail(1).iloc[0,0]

    
    valid_status =  ["completed","in_progress","pending","cancelled"]
    valid_priority = ["urgent","high","medium","low"]

    try:
        if client_id <= valid_client_id_max and service_id <= valid_service_id_max and status in valid_status and priority in valid_priority:
            cur.execute("INSERT INTO jobs(client_id, service_id, date, location, status, priority, quoted_amount, days_taken_for_delivery) VALUES (?,?,?,?,?,?,?,?)", insert_job_data)
            con.commit()
            query = pd.read_sql_query("SELECT * FROM jobs",con)
            print(query.tail(1))
            print("Job Was Successfully Added To Database")
        else:
            print("invalid job input")
    except sqlite3.Error as e:
        print(f'Error was reached: {e}')
        con.rollback()
    


try:
    client_id = int(input("Enter Client ID: "))
    service_id = int(input("Enter Service ID: "))
    date = str(input("Enter Date: ")).strip()
    location = str(input("Enter Location: ")).title()
    status = str(input("Enter Status: ")).strip().lower()
    priority = str(input("Enter Priority Level: ")).strip().lower()
    quoted_amount = float(input("Enter Quoted Amount: ")) #
    days_taken_for_delivery = int(input("Enter Days Taken: "))
    add_job(insert_job_data = (client_id, service_id, date, location, status, priority, quoted_amount, days_taken_for_delivery))
except ValueError as e:
    print(f'Value Error Occurred: {e}')



