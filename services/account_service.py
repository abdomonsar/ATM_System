from services.database_helper import (
    DatabaseHelper
)


class AccountService:

    # Create new account
    @staticmethod
    def create_account(
        full_name,
        phone,
        pin,
        account_number,
        account_type
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        # Validate database connection
        if not connection:

            return (
                False,
                "Database connection failed."
            )

        cursor = connection.cursor()

        try:

            # Check existing phone number
            cursor.execute(
                """
                SELECT id
                FROM users
                WHERE phone = %s
                """,
                (phone,)
            )

            if cursor.fetchone():

                return (
                    False,
                    "Phone number already exists."
                )

            # Check existing account number
            cursor.execute(
                """
                SELECT id
                FROM accounts
                WHERE account_number = %s
                """,
                (account_number,)
            )

            if cursor.fetchone():

                return (
                    False,
                    "Account number already exists."
                )

            # Create new user
            cursor.execute(
                """
                INSERT INTO users (
                    full_name,
                    phone,
                    pin
                )
                VALUES (%s, %s, %s)
                """,
                (
                    full_name,
                    phone,
                    pin
                )
            )

            user_id = cursor.lastrowid

            # Create bank account
            cursor.execute(
                """
                INSERT INTO accounts (
                    user_id,
                    account_number,
                    account_type
                )
                VALUES (%s, %s, %s)
                """,
                (
                    user_id,
                    account_number,
                    account_type
                )
            )

            connection.commit()

            return (
                True,
                "Account created successfully."
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Create account error: {error}"
            )

            return (
                False,
                "Failed to create account."
            )

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )

    