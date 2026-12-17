import sqlite3
import initial_data

con = sqlite3.connect(r"sql_capstone_project/drone_operations.db")
cur = con.cursor()

#Enable foreign keys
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


con.commit()
con.close()

