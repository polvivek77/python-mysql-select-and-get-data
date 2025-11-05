import mysql.connector
mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    passwd = "password@123",
    database = "firstdb"
)

mycursor = mydb.cursor()
mycursor.execute("select * from residents")
myoutput = mycursor.fetchall()
for row in myoutput:
    print(row)
