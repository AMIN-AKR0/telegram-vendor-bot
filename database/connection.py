import mysql.connector
from mysql.connector import Error


class DatabaseConnection:
    def __init__(self):
        self.connection = None


    def connect(self):
        try:
            self.connection = mysql.connector.connect(host="localhost", user="root", password="", database="telegram-bank")

            return self.connection


        except Error as e:
            print(f"❌ Database Error: {e}")

            return None


    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()