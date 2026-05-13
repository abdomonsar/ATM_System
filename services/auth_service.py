from services.database_helper import (
    DatabaseHelper
)


class AuthService:

    # Validate account PIN
    @staticmethod
    def validate_pin(
        account_number,
        pin
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        # Validate database connection
        if not connection:

            return "db_error"

        cursor = connection.cursor()

        try:

            # Get account data
            cursor.execute(
                """
                SELECT
                    users.pin,
                    users.is_locked
                FROM users
                JOIN accounts
                    ON users.id = accounts.user_id
                WHERE accounts.account_number = %s
                """,
                (account_number,)
            )

            user = cursor.fetchone()

            # Account does not exist
            if not user:

                return "not_found"

            saved_pin = str(user[0])

            is_locked = user[1]

            # Account is locked
            if is_locked:

                return "locked"

            # Valid PIN
            if saved_pin == str(pin):

                return "success"

            # Invalid PIN
            return "invalid"

        except Exception as error:

            print(
                f"Login error: {error}"
            )

            return "error"

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )

    # Lock customer account
    @staticmethod
    def lock_account(account_number):

        connection = (
            DatabaseHelper.get_connection()
        )

        # Validate database connection
        if not connection:

            return False

        cursor = connection.cursor()

        try:

            cursor.execute(
                """
                UPDATE users
                JOIN accounts
                    ON users.id = accounts.user_id
                SET users.is_locked = TRUE
                WHERE accounts.account_number = %s
                """,
                (account_number,)
            )

            connection.commit()

            return True

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Lock account error: {error}"
            )

            return False

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )