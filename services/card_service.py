import random

from services.database_helper import (
    DatabaseHelper
)


class CardService:

    # Generate card number
    @staticmethod
    def generate_card_number():

        numbers = [

            str(
                random.randint(1000, 9999)
            )

            for _ in range(4)
        ]

        return " ".join(numbers)

    # Generate CVV
    @staticmethod
    def generate_cvv():

        return str(
            random.randint(100, 999)
        )

    # Generate expiry date
    @staticmethod
    def generate_expiry_date():

        month = str(
            random.randint(1, 12)
        ).zfill(2)

        year = str(
            random.randint(28, 35)
        )

        return f"{month}/{year}"

    # Create virtual card
    @staticmethod
    def create_virtual_card(
        account_number
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return (
                False,
                "Database connection failed."
            )

        cursor = connection.cursor(
            dictionary=True
        )

        try:

            # Check existing card
            cursor.execute(
                """
                SELECT *
                FROM virtual_cards
                WHERE account_number = %s
                """,
                (account_number,)
            )

            existing_card = (
                cursor.fetchone()
            )

            # Card already exists
            if existing_card:

                return (
                    True,
                    existing_card
                )

            # Generate card data
            card_number = (
                CardService.generate_card_number()
            )

            cvv = (
                CardService.generate_cvv()
            )

            expiry_date = (
                CardService.generate_expiry_date()
            )

            # Save card
            cursor.execute(
                """
                INSERT INTO virtual_cards (

                    account_number,
                    card_number,
                    cvv,
                    expiry_date

                )

                VALUES (%s, %s, %s, %s)
                """,
                (
                    account_number,
                    card_number,
                    cvv,
                    expiry_date
                )
            )

            connection.commit()

            # Return generated card
            return (
                True,
                {
                    "account_number":
                    account_number,

                    "card_number":
                    card_number,

                    "cvv":
                    cvv,

                    "expiry_date":
                    expiry_date
                }
            )

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Card service error: {error}"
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