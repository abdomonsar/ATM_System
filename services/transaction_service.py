
from services.database_helper import (
    DatabaseHelper  
)


class TransactionService:

    # Get all account transactions
    @staticmethod
    def get_transactions(
        account_number
    ):

         
        connection = (
           DatabaseHelper.get_connection()
        )

        # Validate database connection
        if not connection:

            return []

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            # Get account transactions
            cursor.execute(
                """
                SELECT

                    sender_account,
                    receiver_account,
                    transaction_type,
                    amount,
                    transaction_date

                FROM transactions

                WHERE

                    sender_account = %s
                    OR receiver_account = %s

                ORDER BY transaction_date DESC
                """,
                (
                    account_number,
                    account_number
                )
            )

            return cursor.fetchall()

        except Exception as error:

            print(
                f"Transaction history error: {error}"
            )

            return []

        finally:

             DatabaseHelper.close_connection(
                 connection,
                 cursor
             )

    # Add new transaction
    @staticmethod
    def add_transaction(

        sender_account,
        receiver_account,
        transaction_type,
        amount

    ):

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
                INSERT INTO transactions (

                    sender_account,
                    receiver_account,
                    transaction_type,
                    amount,
                    transaction_date

                )

                VALUES (

                    %s,
                    %s,
                    %s,
                    %s,
                    NOW()

                )
                """,
                (
                    sender_account,
                    receiver_account,
                    transaction_type,
                    amount
                )
            )

            connection.commit()

            return True

        except Exception as error:

            DatabaseHelper.rollback(connection)

            print(
                f"Add transaction error: {error}"
            )

            return False

        finally:

                DatabaseHelper.close_connection(
                    connection,
                    cursor
                )

    # Get recent transactions
    @staticmethod
    def get_recent_transactions(
        account_number,
        limit=3
    ):

        connection = (
           DatabaseHelper.get_connection()
        )

        # Validate database connection
        if not connection:

            return []

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            cursor.execute(
                """
                SELECT

                    sender_account,
                    receiver_account,
                    transaction_type,
                    amount,
                    transaction_date

                FROM transactions

                WHERE

                    sender_account = %s
                    OR receiver_account = %s

                ORDER BY transaction_date DESC

                LIMIT %s
                """,
                (
                    account_number,
                    account_number,
                    limit
                )
            )

            return cursor.fetchall()

        except Exception as error:

            print(
                f"Recent transaction error: {error}"
            )

            return []

        finally:

             DatabaseHelper.close_connection(
                 connection,
                 cursor
             )