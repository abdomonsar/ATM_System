import mysql.connector


def connect_db():

    try:

        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="atm_system",

            # =================================================
            # CONNECTION TIMEOUT
            # =================================================

            connection_timeout=5
        )

        return connection

    except mysql.connector.Error as error:

        print(
            f"Database connection error: {error}"
        )

        return None