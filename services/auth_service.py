from services.database_helper import (
    DatabaseHelper
)


class AuthService:

    MAX_ATTEMPTS = 3


    # Validate Account PIN
    
    @staticmethod
    def validate_pin(
        account_number,
        pin
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return "db_error"

        cursor = connection.cursor()

        try:

           
            # Get account data
            
            cursor.execute(
                """
                SELECT

                    users.pin,
                    users.is_locked,
                    users.failed_attempts

                FROM users

                JOIN accounts
                    ON users.id = accounts.user_id

                WHERE accounts.account_number = %s
                """,
                (
                    account_number,
                )
            )

            user = cursor.fetchone()

          
            # Account Not Found
         
            if not user:

                return "not_found"

            saved_pin = str(user[0])

            is_locked = user[1]

            failed_attempts = int(user[2])

           
            # Account Locked
         
            if is_locked:

                return "locked"

           
            # Valid PIN
           
            if saved_pin == str(pin):

                AuthService.reset_attempts(
                    account_number
                )

                return "success"

          
            # Increase Attempts
           
            failed_attempts += 1

            cursor.execute(
                """
                UPDATE users

                JOIN accounts
                    ON users.id = accounts.user_id

                SET users.failed_attempts = %s

                WHERE accounts.account_number = %s
                """,
                (
                    failed_attempts,
                    account_number
                )
            )

            connection.commit()

          
            # Lock Account
           
            if failed_attempts >= (
                AuthService.MAX_ATTEMPTS
            ):

                AuthService.lock_account(
                    account_number
                )

                return "locked"

           
            # Invalid PIN
           
            return {
                "status": "invalid",
                "remaining":
                (
                    AuthService.MAX_ATTEMPTS
                    - failed_attempts
                )
            }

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

   
    # Reset Failed Attempts
    
    @staticmethod
    def reset_attempts(
        account_number
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

        if not connection:

            return False

        cursor = connection.cursor()

        try:

            cursor.execute(
                """
                UPDATE users

                JOIN accounts
                    ON users.id = accounts.user_id

                SET users.failed_attempts = 0

                WHERE accounts.account_number = %s
                """,
                (
                    account_number,
                )
            )

            connection.commit()

            return True

        except Exception as error:

            DatabaseHelper.rollback(
                connection
            )

            print(
                f"Reset attempts error: {error}"
            )

            return False

        finally:

            DatabaseHelper.close_connection(
                connection,
                cursor
            )

   
    # Lock Account
   
    @staticmethod
    def lock_account(
        account_number
    ):

        connection = (
            DatabaseHelper.get_connection()
        )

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
                (
                    account_number,
                )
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