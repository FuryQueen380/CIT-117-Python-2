# Name: Alexis Rich
# Assignment: SQL and Python
# Reflection:
#   What did you like about this project?
#       I liked seeing how Python and SQL interacted, and how easy it can be to establish such a system.
#       The C# Project like this was a lot more painful, in no small part due to having to use Microsoft SQL Server
#   What did you struggle with?
#       Overcoming the dread so I could start, for one.
#       After that, I feel like a lot of this code didn't come from myself;
#       I did a lot of Script-Kiddie-ing from past work and provided examples to get through it.
#   How does decoration work?  How does it help coders write better code?
#       Are we still meant to answer this one?  It inserts new script into extant functions, so the extant functions can do more, right?
#   How do DDL and DML statements work?  How did you use them?
#       DDL defines the outlines of the tables, and DML changes the contents therein.
#       All the DDL is in the createTables() function, and just serves to create the tables.
#       The DML is in Part 1 of the Main() function, and operates to add the data from the .txt's into the database
#   How does SQL Select Joins work in your code?
#       They work to reference related tables in a table call so more information can be provided.
#       I'm not really sure I understand the question.
#   Share two things you learned in this assignment:
#       1. SQLite is significantly quicker and easier to set up
#       2. Shorthand Ifs work like a charm in fstrings
#
#   At time of writing, lines 62-83 are explicit; I'd like to try and make them an adaptive and callable function,
#       but I don't have the gas.  Maybe on a revision before final submission.

# The docks
import sqlite3

# Global variables

# Create tables
def createTables(dbConnection):
    bTablesExist = False
    try:
        dbConnection.execute("CREATE TABLE Employee(EmployeeId int PRIMARY KEY, Name text)")
        dbConnection.execute("CREATE TABLE Pay(EmployeeId int, Year int, Earnings real)")
        dbConnection.execute("CREATE TABLE SocialSecurityMin(Year int PRIMARY Key, Minimum real)")
    except sqlite3.OperationalError:
        bTablesExist = True
        print("\nTables already exist.\nPulling extant data instead.\n")
    return bTablesExist

# Import data from text files (file reader into db writer)
def dataImport(fileName):
    inputFile = open(fileName)
    sAllData = inputFile.read()
    inputFile.close()
    lstAllData = sAllData.split('\n')
    return lstAllData

def main():
    # PART 1
    # Database connection & table creation
    connection = sqlite3.connect('AVR_SQL_and_Python.sqlite')
    cursor = connection.cursor()
    bTablesExist = createTables(connection)

    # Conditional table creation
    # This is definitely functionable, but I need a Minimum Shippable Product rn
    if not bTablesExist:
        lstEmployees = dataImport('Employee.txt')
        for employee in lstEmployees[1:]:
            sEmployeeSplit = employee.split(',')
            iIdEmployee = sEmployeeSplit[0]
            sName = sEmployeeSplit[1]
            sInsertStatement = f"INSERT INTO Employee(EmployeeID, Name) VALUES('{iIdEmployee}', '{sName}')"
            cursor.execute(sInsertStatement)
        lstPay = dataImport('Pay.txt')
        for pay in lstPay[1:]:
            sPaySplit = pay.split(',')
            iIdPay = int(sPaySplit[0])
            iYearPay = int(sPaySplit[1])
            fEarnings = float(sPaySplit[2])
            sInsertStatement = f"INSERT INTO Pay(EmployeeID, Year, Earnings) VALUES('{iIdPay}', '{iYearPay}', '{fEarnings}')"
            cursor.execute(sInsertStatement)
        lstSSMin = dataImport('SocialSecurityMinimum.txt')
        for year in lstSSMin[1:]:
            sYearSplit = year.split(',')
            iYearSSMin = int(sYearSplit[0])
            fMin = float(sYearSplit[1])
            sInsertStatement = f"INSERT INTO SocialSecurityMin(Year, Minimum) VALUES('{iYearSSMin}', '{fMin}')"
            cursor.execute(sInsertStatement)
        connection.commit()
        # connection.close()


    # PART 2
    sSelectStatement = ("SELECT b.Name, a.Year, a.Earnings, c.Minimum "
                        "FROM Pay as a LEFT JOIN Employee as b LEFT JOIN SocialSecurityMin as c "
                        "WHERE a.EmployeeId = b.EmployeeId AND a.Year = c.Year "
                        "ORDER BY b.Name, a.Year Desc")
    cursor.execute(sSelectStatement)
    print("Employee Name     Year      Earnings      Minimum   Include")
    for record in cursor.fetchall():
        print(f"{record[0]:15s}   {record[1]}    {record[2]:>10,.2f}    {record[3]:>9,.2f}   {'Yes' if record[2]>=record[3] else 'No'}")
        # That might've been my only time all semester in any class that I used a Shorthand If
        # Funny as that thought is, it's cool that Shorthand If works in there like that

    # Almost forgot this.  That would've been BAD
    connection.close()

main()