from services.database_helper import (
    DatabaseHelper
)


class ChangePinService:

    @staticmethod
    def change_pin(
        account_number,
        current_pin,
        new_pin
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

            # Get current PIN
            cursor.execute(
                """
                SELECT users.pin
                FROM users
                JOIN accounts
                    ON users.id = accounts.user_id
                WHERE accounts.account_number = %s
                """,
                (account_number,)
            )

            user = cursor.fetchone()

            # Account not found
            if not user:

                raise Exception(
                    "Account not found."
                )

            saved_pin = str(user[0])

            # Validate current PIN
            if saved_pin != str(current_pin):

                raise Exception(
                    "Current PIN is incorrect."
                )

            # Update new PIN
            cursor.execute(
                """
                UPDATE users
                JOIN accounts
                    ON users.id = accounts.user_id
                SET users.pin = %s
                WHERE accounts.account_number = %s
                """,
                (
                    new_pin,
                    account_number
                )
            )

            connection.commit()

            return (
                True,
                "PIN changed successfully."
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Change PIN error: {error}"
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