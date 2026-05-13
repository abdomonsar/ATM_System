from database.db_connection import (
    connect_db
)


class DatabaseHelper:

    # Create database connection
    @staticmethod
    def get_connection():

        return connect_db()

    # Close database resources
    @staticmethod
    def close_connection(
        connection,
        cursor=None
    ):

        try:

            if cursor:

                cursor.close()

            if connection:

                connection.close()

        except Exception as error:

            print(
                f"Database close error: {error}"
            )

    # Rollback transaction safely
    @staticmethod
    def rollback(
        connection
    ):

        try:

            if connection:

                connection.rollback()

        except Exception as error:

            print(
                f"Rollback error: {error}"
            )