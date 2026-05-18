import random

from services.database_helper import (
    DatabaseHelper
)

 

from services.withdraw_service import (
    WithdrawService
)

from services.deposit_service import (
    DepositService
)


class RemittanceService:

    MIN_AMOUNT = 100
    MAX_AMOUNT = 5000

    VALID_PREFIXES = (
        "77",
        "71",
        "73",
        "78"
    )

    # Validate Yemen phone number
    @staticmethod
    def validate_phone_number(
        phone_number
    ):

        # Numbers only
        if not phone_number.isdigit():

            return False

        # Must be 9 digits
        if len(phone_number) != 9:

            return False

        # Validate prefixes
        if not phone_number.startswith(
            RemittanceService.VALID_PREFIXES
        ):

            return False

        return True

    # Generate transfer number
    @staticmethod
    def generate_transfer_number():

        random_number = random.randint(
            100000,
            999999
        )

        return f"TRX-{random_number}"

    # Send remittance
    @staticmethod
    def send_remittance(
        sender_name,
        receiver_name,
        phone_number,
        network_name,
        amount
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return (
                False,
                "Database connection failed.",
                None
            )

        cursor = connection.cursor()

        try:

            amount = float(amount)

            # Validate phone number
            if not RemittanceService.validate_phone_number(
                phone_number
            ):

                raise Exception(
                    "Phone number must contain 9 digits "
                    "and start with 77, 71, 73, or 78."
                )

            # Validate amount
            if amount < RemittanceService.MIN_AMOUNT:

                raise Exception(
                    f"Minimum transfer amount "
                    f"is ${RemittanceService.MIN_AMOUNT}."
                )

            if amount > RemittanceService.MAX_AMOUNT:

                raise Exception(
                    f"Maximum transfer amount "
                    f"is ${RemittanceService.MAX_AMOUNT}."
                )

            # Withdraw amount from account
            withdraw_success = (
                WithdrawService.withdraw(
                    sender_name,
                    amount
                )
            )

            if not withdraw_success:

                raise Exception(
                    "Insufficient balance."
                )

            # Generate transfer number
            transfer_number = (
                RemittanceService.generate_transfer_number()
            )

            # Insert remittance
            cursor.execute(
                """
                INSERT INTO remittances (

                    transfer_number,
                    sender_name,
                    receiver_name,
                    phone_number,
                    network_name,
                    amount

                )

                VALUES (
                    %s,
                    %s,
                    %s,
                    %s,
                    %s,
                    %s
                )
                """,
                (
                    transfer_number,
                    sender_name,
                    receiver_name,
                    phone_number,
                    network_name,
                    amount
                )
            )

            connection.commit()

            return (
                True,
                (
                    "Remittance sent successfully.\n\n"
                    f"Transfer Number:\n"
                    f"{transfer_number}"
                ),
                transfer_number
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Send remittance error: {error}"
            )

            return (
                False,
                str(error),
                None
            )

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )

    # Collect remittance
    @staticmethod
    def collect_remittance(
        transfer_number,
        receiver_name,
        phone_number,
        amount
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return (
                False,
                "Database connection failed.",
                None
            )

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            # Validate phone number
            if not RemittanceService.validate_phone_number(
                phone_number
            ):

                raise Exception(
                    "Phone number must contain 9 digits "
                    "and start with 77, 71, 73, or 78."
                )

            # Validate remittance
            cursor.execute(
                """
                SELECT *
                FROM remittances
                WHERE transfer_number = %s
                AND receiver_name = %s
                AND phone_number = %s
                AND amount = %s
                AND status = 'Pending'
                """,
                (
                    transfer_number,
                    receiver_name,
                    phone_number,
                    amount
                )
            )

            remittance = cursor.fetchone()

            if not remittance:

                raise Exception(
                    "Invalid transfer information."
                )

            # Validate bank account owner
            cursor.execute(
                """
                SELECT accounts.account_number

                FROM accounts

                INNER JOIN users
                ON accounts.user_id = users.id

                WHERE users.full_name = %s
                AND users.phone = %s
                """,
                (
                    receiver_name,
                    phone_number
                )
            )

            account = cursor.fetchone()

            if not account:

                raise Exception(
                    "No bank account matches this information."
                )

            receiver_account = (
                account["account_number"]
            )

            # Add amount to account
            deposit_success = (
                DepositService.deposit(
                    receiver_account,
                    float(remittance["amount"])
                )
            )

            if not deposit_success:

                raise Exception(
                    "Failed to add balance."
                )

            # Update remittance status
            cursor.execute(
                """
                UPDATE remittances
                SET status = 'Collected'
                WHERE id = %s
                """,
                (
                    remittance["id"],
                )
            )

            connection.commit()

            return (
                True,
                (
                    "Remittance collected "
                    "successfully.\n\n"
                    f"Amount:\n"
                    f"${float(remittance['amount']):,.2f}"
                ),
                remittance
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Collect remittance error: {error}"
            )

            return (
                False,
                str(error),
                None
            )

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )