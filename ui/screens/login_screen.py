import customtkinter as ctk
import requests

from ui.themes import *

from ui.components import (
    CustomButton,
    CustomMessageBox,
    CustomInputField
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

       
        # Send Login Request To API
      
        try:

            response = requests.post(

                "http://127.0.0.1:5000/login",

                json={

                    "account_number":
                    account_number,

                    "pin":
                    pin
                }
            )

            data = response.json()

        except Exception:

            self.show_message(

                "Server Offline",

                "Unable to connect to API server.",

                "error"
            )

            return

        
        # Login Success
       
        if data["success"]:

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
       
        if response.status_code == 403:

            self.show_message(

                "Account Locked",

                data["message"],

                "error"
            )

            return

       
        # Invalid Login
       
        if response.status_code == 401:

            remaining = data[
                "remaining_attempts"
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
        
        if response.status_code == 404:

            self.show_message(

                "Login Failed",

                data["message"],

                "warning"
            )

            return

     
        # System Error
       
        self.show_message(

            "System Error",

            data["message"],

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