import customtkinter as ctk

from ui.themes import *
from ui.components import(
    CustomButton,
    CustomMessageBox,
    CustomInputField
)

from services.auth_service import (
    AuthService
)

from ui.screens.dashboard_screen import (
    DashboardScreen
)

 

class LoginScreen(ctk.CTkFrame):

    # Store login attempts globally
    login_attempts = {}

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color=BACKGROUND_COLOR
        )

        # Save parent window
        self.parent = parent

        # Maximum login attempts
        self.max_attempts = 3

        # Show login frame
        self.pack(
            fill="both",
            expand=True
        )

        # Main title
        title = ctk.CTkLabel(
            self,
            text="SMART ATM SYSTEM",
            font=TITLE_FONT,
            text_color=TEXT_COLOR
        )

        title.pack(
            pady=(90, 20)
        )

        # Subtitle
        subtitle = ctk.CTkLabel(
            self,
            text="Secure Banking Login",
            font=NORMAL_FONT,
            text_color="#94A3B8"
        )

        subtitle.pack(
            pady=(0, 40)
        )

        # Account number entry
        
        self.account_input = CustomInputField(
            self,
            label_text="Account Number",
            placeholder="Enter account number",
            width=340,
            height=60
        )
        self.account_input.pack(
                pady=12
        )

        # PIN entry
         
        self.pin_input = CustomInputField(
            self,
            label_text="PIN",
            placeholder="Enter PIN",
            width=340,
            height=60,
            show="*"
        )
        self.pin_input.pack(
            pady=12
        )

        # Login button
        self.login_button = CustomButton(
            self,
            text="Login",
            command=self.login,
            width=340,
            height=58
        )

        self.login_button.pack(
            pady=35
        )

        # Remaining attempts label
        self.attempts_label = ctk.CTkLabel(
            self,
            text="Remaining Attempts: 3",
            font=SMALL_BUTTON_FONT,
            text_color="#F59E0B"
        )

        self.attempts_label.pack(
            pady=(0, 20)
        )

    # Handle login process
    def login(self):

        # Get user input
        account_number = (
            self.account_input.get().strip()
        )

        pin = (
            self.pin_input.get().strip()
        )

        # Validate empty fields
        if not account_number or not pin:

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "All fields are required.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Initialize login attempts
        if account_number not in LoginScreen.login_attempts:

            LoginScreen.login_attempts[
                account_number
            ] = self.max_attempts

        # Validate account credentials
        login_result = (
            AuthService.validate_pin(
                account_number,
                pin
            )
        )

        # Login success
        if login_result == "success":

            LoginScreen.login_attempts[
                account_number
            ] = self.max_attempts

            self.attempts_label.configure(
                text=(
                    f"Remaining Attempts: "
                    f"{self.max_attempts}"
                )
            )

            dialog = CustomMessageBox(
                self,
                "Login Success",
                "Welcome back to Smart ATM System.",
                "success"
            )

            self.wait_window(dialog)

            self.destroy()

            DashboardScreen(
                self.parent,
                account_number
            )

        # Account locked
        elif login_result == "locked":

            dialog = CustomMessageBox(
                self,
                "Account Locked",
                "Your account is locked.\n\n"
                "Please contact support:\n"
                "1189",
                "error"
            )

            self.wait_window(dialog)

        # Invalid login credentials
        elif (
            login_result == "invalid"
            or login_result == "not_found"
        ):

            # Decrease remaining attempts
            LoginScreen.login_attempts[
                account_number
            ] -= 1

            remaining = (
                LoginScreen.login_attempts[
                    account_number
                ]
            )

            # Update attempts label
            self.attempts_label.configure(
                text=(
                    f"Remaining Attempts: "
                    f"{remaining}"
                )
            )

            # Lock account after maximum attempts
            if remaining <= 0:

                AuthService.lock_account(
                    account_number
                )

                dialog = CustomMessageBox(
                    self,
                    "Account Locked",
                    "Too many failed attempts.\n\n"
                    "Your account has been locked.\n\n"
                    "Please contact support:\n"
                    "1189",
                    "error"
                )

                self.wait_window(dialog)

                return

            # Failed login message
            dialog = CustomMessageBox(
                self,
                "Login Failed",
                "Invalid account number or PIN.\n\n"
                f"Remaining Attempts: "
                f"{remaining}",
                "warning"
            )

            self.wait_window(dialog)

        # Database connection error
        elif login_result == "db_error":

            dialog = CustomMessageBox(
                self,
                "Database Offline",
                "Unable to connect to database server.\n\n"
                "Please try again later.",
                "error"
            )

            self.wait_window(dialog)

        # Unexpected system error
        else:

            dialog = CustomMessageBox(
                self,
                "System Error",
                "Something went wrong.",
                "error"
            )

            self.wait_window(dialog)