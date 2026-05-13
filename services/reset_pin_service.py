import random

from services.database_helper import (
    DatabaseHelper
)


class ResetPinService:

    # Search customer account
    @staticmethod
    def search_account(
        account_number,
        phone_number
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        # Validate database connection
        if not connection:

            return None

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            # Search customer account
            cursor.execute(
                """
                SELECT
                    users.full_name,
                    users.phone,
                    accounts.account_number,
                    accounts.account_type,
                    accounts.balance
                FROM users
                JOIN accounts
                    ON users.id = accounts.user_id
                WHERE
                    accounts.account_number = %s
                    AND users.phone = %s
                """,
                (
                    account_number,
                    phone_number
                )
            )

            return cursor.fetchone()

        except Exception as error:

            print(
                f"Search account error: {error}"
            )

            return None

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )

    # Reset customer PIN
    @staticmethod
    def reset_pin(
        account_number,
        phone_number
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

            # Check account existence
            cursor.execute(
                """
                SELECT users.id
                FROM users
                JOIN accounts
                    ON users.id = accounts.user_id
                WHERE
                    accounts.account_number = %s
                    AND users.phone = %s
                """,
                (
                    account_number,
                    phone_number
                )
            )

            user = cursor.fetchone()

            # Account not found
            if not user:

                raise Exception(
                    "Account not found."
                )

            user_id = user[0]

            # Generate new 4-digit PIN
            new_pin = str(
                random.randint(
                    1000,
                    9999
                )
            )

            # Update customer PIN
            cursor.execute(
                """
                UPDATE users
                SET
                    pin = %s,
                    is_locked = 0
                WHERE id = %s
                """,
                (
                    new_pin,
                    user_id
                )
            )

            connection.commit()

            return (
                True,
                f"PIN reset successfully.\n\n"
                f"New PIN: {new_pin}"
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Reset PIN error: {error}"
            )

            return (
                False,
                str(error)
            )

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )