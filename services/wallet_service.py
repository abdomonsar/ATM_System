from services.database_helper import (
    DatabaseHelper
)


class WalletService:

    MIN_TRANSACTION = 100
    MAX_TRANSACTION = 5000

    # Validate wallet account
    @staticmethod
    def validate_wallet(
        wallet_name,
        phone_number
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return None

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            cursor.execute(
                """
                SELECT *
                FROM wallets
                WHERE wallet_name = %s
                AND phone_number = %s
                """,
                (
                    wallet_name,
                    phone_number
                )
            )

            wallet = cursor.fetchone()

            return wallet

        except Exception as error:

            print(
                f"Validate wallet error: {error}"
            )

            return None

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )

    # Get wallet balance
    @staticmethod
    def get_wallet_balance(
        wallet_name,
        phone_number
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return 0

        cursor = connection.cursor()

        try:

            cursor.execute(
                """
                SELECT balance
                FROM wallets
                WHERE wallet_name = %s
                AND phone_number = %s
                """,
                (
                    wallet_name,
                    phone_number
                )
            )

            result = cursor.fetchone()

            if result:

                return float(result[0])

            return 0

        except Exception as error:

            print(
                f"Get wallet balance error: {error}"
            )

            return 0

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )

    # Deposit to wallet
    @staticmethod
    def deposit_to_wallet(
        wallet_name,
        phone_number,
        amount
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return (
                False,
                "Database connection failed."
            )

        cursor = connection.cursor()

        try:

            amount = float(amount)

            # Validate transaction limits
            if amount < WalletService.MIN_TRANSACTION:

                raise Exception(
                    f"Minimum deposit amount is "
                    f"${WalletService.MIN_TRANSACTION}."
                )

            if amount > WalletService.MAX_TRANSACTION:

                raise Exception(
                    f"Maximum deposit amount is "
                    f"${WalletService.MAX_TRANSACTION}."
                )

            # Validate wallet
            cursor.execute(
                """
                SELECT balance
                FROM wallets
                WHERE wallet_name = %s
                AND phone_number = %s
                """,
                (
                    wallet_name,
                    phone_number
                )
            )

            wallet = cursor.fetchone()

            if not wallet:

                raise Exception(
                    "Wallet account not found."
                )

            # Update wallet balance
            cursor.execute(
                """
                UPDATE wallets
                SET balance = balance + %s
                WHERE wallet_name = %s
                AND phone_number = %s
                """,
                (
                    amount,
                    wallet_name,
                    phone_number
                )
            )

            connection.commit()

            # Get updated balance
            new_balance = (
                WalletService.get_wallet_balance(
                    wallet_name,
                    phone_number
                )
            )

            return (
                True,
                f"Wallet deposit completed "
                f"successfully.\n\n"
                f"Amount: ${amount:,.2f}\n"
                f"Current Balance: "
                f"${new_balance:,.2f}"
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Wallet deposit error: {error}"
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

    # Withdraw from wallet
    @staticmethod
    def withdraw_from_wallet(
        wallet_name,
        phone_number,
        amount
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return (
                False,
                "Database connection failed."
            )

        cursor = connection.cursor()

        try:

            amount = float(amount)

            # Validate transaction limits
            if amount < WalletService.MIN_TRANSACTION:

                raise Exception(
                    f"Minimum withdrawal amount "
                    f"is ${WalletService.MIN_TRANSACTION}."
                )

            if amount > WalletService.MAX_TRANSACTION:

                raise Exception(
                    f"Maximum withdrawal amount "
                    f"is ${WalletService.MAX_TRANSACTION}."
                )

            # Validate wallet
            cursor.execute(
                """
                SELECT balance
                FROM wallets
                WHERE wallet_name = %s
                AND phone_number = %s
                """,
                (
                    wallet_name,
                    phone_number
                )
            )

            wallet = cursor.fetchone()

            if not wallet:

                raise Exception(
                    "Wallet account not found."
                )

            current_balance = float(wallet[0])

            # Validate balance
            if current_balance < amount:

                raise Exception(
                    "Insufficient wallet balance."
                )

            # Update wallet balance
            cursor.execute(
                """
                UPDATE wallets
                SET balance = balance - %s
                WHERE wallet_name = %s
                AND phone_number = %s
                """,
                (
                    amount,
                    wallet_name,
                    phone_number
                )
            )

            connection.commit()

            # Get updated balance
            new_balance = (
                WalletService.get_wallet_balance(
                    wallet_name,
                    phone_number
                )
            )

            return (
                True,
                f"Wallet withdrawal completed "
                f"successfully.\n\n"
                f"Amount: ${amount:,.2f}\n"
                f"Current Balance: "
                f"${new_balance:,.2f}"
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Wallet withdrawal error: {error}"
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