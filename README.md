# Drone Operations Management System Project

A Python-based command-line application for managing drone photography operations using an SQLite relational database.

This project was developed as the final capstone of my SQL and Python database learning block. Its purpose was to apply relational database design, SQL queries, Python programming, input validation and database management concepts in a practical application.

It builds upon my earlier Python projects by introducing persistent data storage, relationships between tables and more extensive application functionality.

# Project Overview

The Drone Operations Management System allows users to manage information relating to clients, servicesd and jobs through a terminal interface.
Rather than storing information in Python lists of dictionaries the application uses a SQLite database to maintain records between sessions.
The project also includes a seperate data analysis componenet using Pandas and Matplotlib to explore the stored information.

# Features

## Data Management:
1. Store client, service and job records in a relational database.
2. Add new clients, services and jobs.
3. Update existing records.
4. Delete jobs.
5. View stored job information.
6. Maintain relationships using primary and foreign keys.

## Searching and Filtering:

1. Search for jobs using various criteria, including:
2. Job ID
3. Client name
4. Company name
5. Email address
6. Job date
7. Location
8. Job status
9. Priority
10. Quoted amount and price ranges

## Data Validation and Integrity
1. Parameterised SQL queries to reduce SQL injection risks.
2. Database constraints, including NOT NULL, UNIQUE, CHECK and foreign keys.
3. Python input validation and exception handling.
4. SQLite transactions using commit() and rollback().

## Data Analysis
A separate Jupyter Notebook (analysis.ipynb) explores the synthetic drone operations dataset using SQL, Pandas and Matplotlib.
The analysis includes:
1. Jobs by service: Counts the number of jobs associated with each service.
2. Total quoted value: Calculates the combined quoted amount across all recorded jobs.
3. Average quote by service: Compares average quoted amounts across different drone services.
4. Client analysis: Calculates total quoted values and job counts for individual clients.
5. Job status distribution: Uses a horizontal bar chart to visualise the distribution of completed, pending, cancelled and in-progress jobs.

## Key Findings

1. The synthetic dataset contains 100 jobs with a combined quoted value of $55,365.
2. Construction Progress Monitoring has the highest number of recorded jobs (19), while 3D Photogrammetry has the highest average quoted value per job (approximately $1,072).
3. Most jobs are marked as completed (86%), with relatively few pending, cancelled or in-progress records.

These findings are based entirely on fictional data generated for programming practice and do not represent actual business performance.

# Technology Used:
1. Python - Application logic and terminal interface
2. SQLite - Relational database and persistent storage
3. SQL - Database creation, querying and modification
4. Pandas - Data exploration, processing and analysis
5. Matplotlib - Data visualisation
6. Jupyter Notebook - Exploratory data analysis 
7. Git and GitHub - Version control and project documentation

# Database Structure
The database contains three primary tables:
1. Clients - Stores information about customers, including names, email addresses and companies.
2. Services - Contains the drone photography services available, alongside standard quoted prices and estimated delivery times.
3. Jobs - Stores individual photography jobs, including the associated client, service, date, location, status, priority, quoted amount and delivery time.

Each client can have multiple jobs, and each service can be associated with multiple jobs. This structure reduces unnecessary data duplication and allows information to be retrieved using SQL joins.

## Running the project
1. Download or clone this repository.
2. Install the required Python packages:
    pip install -r requirements.txt
3. Initialise the database if required using database.py
4. Run the application main.py in terminal.
Note: Database file paths may need adjustment depending on the directory from which the application is executed.

# Testing
Testing was performed using a combination of manual verification and a separate Python testing file.
SQLite's in-memory database functionality (:memory:) was used to create an isolated environment for experimenting with database operations without modifying the main database.
Testing focused on database operations, constraints and expected behaviour when handling different inputs.
Some test results were also manually compared with expected outcomes.
A future improvement would be to implement automated unit tests that directly exercise the application's reusable functions.

# Dataset
The project uses synthetic sample data representing fictional drone photography operations.
The records were created for educational purposes and to demonstrate the application's functionality.
They should not be interpreted as actual business transactions or operational statistics.

# What I learned
This project helped consolidate my understanding of SQL and relational databases while improving my ability to write python programs.

Key learning outcomes included:
1. Designing databases with multiple related tables.
2. Using primary keys, foreign keys and constraints.
3. Writing SQL queries for retrieving and modifying information.
4. Connecting Python applications to SQLite.
5. Using parameterised queries and handling database errors.
6. Developing functions for different application operations.
7. Building a terminal-based user interface.
8. Experimenting with database testing.
9. Integrating SQL with Pandas for data analysis.

One of my biggest learning experiences was discovering the importance of planning software architecture fully before implementation. Although I planned the database relationships and terminal interface before writing the application, I gave less consideration into how the function swould interact and how testing would be organised. As the application then began to grow, it made it harder to maintain. 
This experience highlighted the importance of sperating responsibilities, designing reusable functions and considering validation and testing earlier in development.

# Limitations and Future Improvements
The application is a learning project rather than production-ready business software.

Several areas could be inproved in future versions:
1. Modular Architecture - Seperating terminal interaction, database operations and validation into independent modules.
2. Automated testing - Introduce a more comprehensive testing suite using pytest or unittest.
3. Input validation - Improve the consistency of validation and error handling across application functions.
4. User interface - Develop a graphical or web-based interface.
5. Additional SQL - sexplore more advanced queries, including subqueries and further analytical operations.
6. Application design - Apply object-oriented programming principles where they would improve the structure.

These improvements provide opportunities to apply concepts form future programming projects.

# Project Context
This is part of my independent programming and data analysis learning journey.
It builds upon my earlier work in Python, Pandas and Matplotlib and represents my first larger application centred on SQL and relational databases.
Future learning will focus on object-oriented programming, API's and geospatial development using tools such as GeoPandas and PostGIS, where I hope to begin to combine skills in GIS and Programming.