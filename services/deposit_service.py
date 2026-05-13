from services.database_helper import (
    DatabaseHelper
)


class DepositService:

    @staticmethod
    def deposit(account_number, amount):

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

            # Validate deposit amount
            if amount <= 0:

                raise Exception(
                    "Amount must be greater than zero."
                )

            if amount < 100:

                raise Exception(
                    "Minimum deposit amount is 100."
                )

            if amount > 5000:

                raise Exception(
                    "Maximum deposit amount is 5000."
                )

            # Check account existence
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

                raise Exception(
                    "Account not found."
                )

            # Calculate new balance
            current_balance = float(account[0])

            new_balance = (
                current_balance + amount
            )

            # Update account balance
            cursor.execute(
                """
                UPDATE accounts
                SET balance = %s
                WHERE account_number = %s
                """,
                (
                    new_balance,
                    account_number
                )
            )

            # Save transaction record
            cursor.execute(
                """
                INSERT INTO transactions (
                    receiver_account,
                    transaction_type,
                    amount
                )
                VALUES (%s, %s, %s)
                """,
                (
                    account_number,
                    "DEPOSIT",
                    amount
                )
            )

            connection.commit()

            return (
                True,
                f"Deposit completed successfully.\n\n"
                f"Deposit Amount: "
                f"${amount:,.2f}\n"
                f"Current Balance: "
                f"${new_balance:,.2f}"
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Deposit error: {error}"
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