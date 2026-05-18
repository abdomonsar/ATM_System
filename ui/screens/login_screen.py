import customtkinter as ctk

from ui.themes import *

from ui.components import (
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

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color=BACKGROUND_COLOR
        )

        self.parent = parent

      
        # Show Frame
        
        self.pack(
            fill="both",
            expand=True
        )

      
        # Title
      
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

    
        # Account Number Input
       
        self.account_input = (
            CustomInputField(
                self,
                label_text="Account Number",
                placeholder=(
                    "Enter account number"
                ),
                width=340,
                height=60
            )
        )

        self.account_input.pack(
            pady=12
        )

      
        # PIN Input
       
        self.pin_input = (
            CustomInputField(
                self,
                label_text="PIN",
                placeholder="Enter PIN",
                width=340,
                height=60,
                show="*"
            )
        )

        self.pin_input.pack(
            pady=12
        )

       
        # Login Button
      
        self.login_button = (
            CustomButton(
                self,
                text="Login",
                command=self.login,
                width=340,
                height=58
            )
        )

        self.login_button.pack(
            pady=35
        )

  
    # Handle Login
   
    def login(self):

       
        # Get User Input
       
        account_number = (
            self.account_input.get().strip()
        )

        pin = (
            self.pin_input.get().strip()
        )

       
        # Validate Empty Fields
     
        if not account_number or not pin:

            self.show_message(

                "Input Error",

                "All fields are required.",

                "error"
            )

            return

      
        # Validate Login
       
        result = (
            AuthService.validate_pin(
                account_number,
                pin
            )
        )

      
        # Login Success
       
        if result == "success":

            self.show_message(

                "Login Success",

                "Welcome back to Smart ATM System.",

                "success"
            )

            self.destroy()

            DashboardScreen(
                self.parent,
                account_number
            )

            return

       
        # Account Locked
       
        if result == "locked":

            self.show_message(

                "Account Locked",

                "Your account is locked.\n\n"
                "Please contact support:\n"
                "1189",

                "error"
            )

            return

      
        # Invalid Login
       
        if isinstance(result, dict):

            remaining = result[
                "remaining"
            ]

            self.show_message(

                "Login Failed",

                "Invalid account number or PIN.\n\n"
                f"Remaining Attempts: "
                f"{remaining}",

                "warning"
            )

            return

      
        # Account Not Found
       
        if result == "not_found":

            self.show_message(

                "Login Failed",

                "Account does not exist.",

                "warning"
            )

            return

       
        # Database Error
      
        if result == "db_error":

            self.show_message(

                "Database Offline",

                "Unable to connect to database "
                "server.\n\n"
                "Please try again later.",

                "error"
            )

            return

       
        # System Error
       
        self.show_message(

            "System Error",

            "Something went wrong.",

            "error"
        )

    
    # Reusable Message Box
   
    def show_message(
        self,
        title,
        message,
        icon
    ):

        dialog = CustomMessageBox(
            self,
            title,
            message,
            icon
        )

        self.wait_window(
            dialog
        )