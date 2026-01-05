import mysql.connector 

dataBase = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    passwd = 'Viswa@135'

    )

cursorObject = dataBase.cursor()

cursorObject.execute("CREATE DATABASE viswa123")

print("All Done!") 