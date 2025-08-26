import mysql.connector

# Replace these values with your server info
connection = mysql.connector.connect(
    host="192.168.1.11",   # IP of the Ubuntu device running MySQL
    user="ben",             # MySQL username you created
    password="Ben-1234", # password for that user
    database=""        # name of your database (or leave out if you don’t have one yet)
)

# if connection.is_connected():
#     print("✅ Connected to MySQL Server")
#
#     cursor = connection.cursor()
#     cursor.execute("SHOW DATABASES;")

    # print("Databases:")
    # for db in cursor:
    #     print(" -", db[0])
    #
    # cursor.close()
print(connection)
input('press any key')
connection.close()

