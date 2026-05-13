from services.database_helper import (
    DatabaseHelper
)


class ProfileService:

    @staticmethod
    def get_profile(account_number):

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

            # Get customer profile data
            cursor.execute(
                """
                SELECT
                    users.full_name,
                    users.phone,
                    users.is_locked,

                    accounts.account_number,
                    accounts.account_type,
                    accounts.balance

                FROM users

                JOIN accounts
                    ON users.id = accounts.user_id

                WHERE accounts.account_number = %s
                """,
                (account_number,)
            )

            profile = cursor.fetchone()

            return profile

        except Exception as error:

            print(
                f"Profile service error: {error}"
            )

            return None

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )