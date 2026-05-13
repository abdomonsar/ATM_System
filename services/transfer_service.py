from services.database_helper import (
    DatabaseHelper
)


class TransferService:

    @staticmethod
    def transfer(
        sender_account,
        receiver_account,
        amount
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

            # Validate transfer amount
            if amount <= 0:

                raise Exception(
                    "Amount must be greater than zero."
                )

            if amount < 100:

                raise Exception(
                    "Minimum transfer amount is 100."
                )

            if amount > 5000:

                raise Exception(
                    "Maximum transfer amount is 5000."
                )

            # Prevent self transfer
            if sender_account == receiver_account:

                raise Exception(
                    "You cannot transfer money "
                    "to your own account."
                )

            # Check sender account
            cursor.execute(
                """
                SELECT balance
                FROM accounts
                WHERE account_number = %s
                """,
                (sender_account,)
            )

            sender = cursor.fetchone()

            if not sender:

                raise Exception(
                    "Sender account not found."
                )

            # Check receiver account
            cursor.execute(
                """
                SELECT balance
                FROM accounts
                WHERE account_number = %s
                """,
                (receiver_account,)
            )

            receiver = cursor.fetchone()

            if not receiver:

                raise Exception(
                    "Receiver account not found."
                )

            # Validate sender balance
            sender_balance = float(sender[0])

            if amount > sender_balance:

                raise Exception(
                    "Insufficient balance."
                )

            # Calculate updated balances
            new_sender_balance = (
                sender_balance - amount
            )

            receiver_balance = float(receiver[0])

            new_receiver_balance = (
                receiver_balance + amount
            )

            # Update sender balance
            cursor.execute(
                """
                UPDATE accounts
                SET balance = %s
                WHERE account_number = %s
                """,
                (
                    new_sender_balance,
                    sender_account
                )
            )

            # Update receiver balance
            cursor.execute(
                """
                UPDATE accounts
                SET balance = %s
                WHERE account_number = %s
                """,
                (
                    new_receiver_balance,
                    receiver_account
                )
            )

            # Save transaction record
            cursor.execute(
                """
                INSERT INTO transactions (
                    sender_account,
                    receiver_account,
                    transaction_type,
                    amount
                )
                VALUES (%s, %s, %s, %s)
                """,
                (
                    sender_account,
                    receiver_account,
                    "TRANSFER",
                    amount
                )
            )

            connection.commit()

            return (
                True,
                f"Transfer completed successfully.\n\n"
                f"Transfer Amount: "
                f"${amount:,.2f}\n"
                f"Remaining Balance: "
                f"${new_sender_balance:,.2f}"
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Transfer error: {error}"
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