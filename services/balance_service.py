from services.database_helper import (
    DatabaseHelper
)


class BalanceService:

    @staticmethod
    def get_balance(account_number):

        connection = (
            DatabaseHelper.get_connection()
        )

        # Validate database connection
        if not connection:

            print(
                "Database connection failed."
            )

            return 0.0

        cursor = connection.cursor()

        try:

            # Get account balance
            cursor.execute(
                """
                SELECT balance
                FROM accounts
                WHERE account_number = %s
                """,
                (account_number,)
            )

            account = cursor.fetchone()

            # Account not found
            if not account:

                print(
                    "Account not found."
                )

                return 0.0

            return float(account[0])

        except Exception as error:

            print(
                f"Balance inquiry error: {error}"
            )

            return 0.0

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )