import customtkinter as ctk
import requests

from ui.themes import *
from ui.components import(
    CustomButton,
    CustomMessageBox,
    CustomInputField
)

# from services.account_service import (
#     AccountService
# )


from ui.base.base_toplevel import (
    BaseToplevel
)

 




class CreateAccountScreen(BaseToplevel):

    def __init__(self, parent):

        super().__init__(
            parent=parent,
            title_text="Create New Account",
            subtitle_text="Create a new customer account",
            width=550,
            height=820
        )

        
        # Full name input
        self.name_input = CustomInputField(

            self,

            label_text="Full Name",

            placeholder="Full Name",

            width=360,

            height=55

        )

        self.name_input.pack(
            pady=12
        )

        # Phone number input
        self.phone_input = CustomInputField(

            self,

            label_text="Phone Number",

            placeholder="Phone Number",

            width=360,

            height=55

        )

        self.phone_input.pack(
            pady=12
        )

        # PIN input
        self.pin_input = CustomInputField(

            self,

            label_text="PIN",

            placeholder="PIN",

            width=360,

            height=55,

            show="*"

        )

        self.pin_input.pack(
            pady=12
        )

        # Account number input
        self.account_input = CustomInputField(

            self,

            label_text="Account Number",

            placeholder="Account Number",

            width=360,

            height=55

        )

        self.account_input.pack(
            pady=12
        )

        # Account type menu
        self.account_type = ctk.CTkOptionMenu(
            self,
            values=[
                "Savings",
                "Current",
                "Business"
            ],
            width=360,
            height=55,
            font=NORMAL_FONT
        )

        self.account_type.pack(
            pady=12
        )

        # Create account button
        create_button = CustomButton(
            self,
            text="Create Account",
            command=self.create_account,
            width=360,
            color=SUCCESS_COLOR
        )

        create_button.pack(
            pady=35
        )

    # Create new account
    def create_account(self):

        full_name = (
            self.name_input.get().strip()
        )

        phone = (
            self.phone_input.get().strip()
        )

        pin = (
            self.pin_input.get().strip()
        )

        account_number = (
            self.account_input.get().strip()
        )

        account_type = (
            self.account_type.get()
        )

        # Validate input fields
        if (
            not full_name
            or not phone
            or not pin
            or not account_number
        ):

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "All fields are required.",
                "error"
            )

            self.wait_window(dialog)

            return

        # PIN validation
        if len(pin) != 4 or not pin.isdigit():

            dialog = CustomMessageBox(
                self,
                "Invalid PIN",
                "PIN must contain 4 digits.",
                "warning"
            )

            self.wait_window(dialog)

            return

        # Create account
        # success, message = (
        #     AccountService.create_account(
        #         full_name,
        #         phone,
        #         pin,
        #         account_number,
        #         account_type
        #     )
        # )
        response = requests.post(

            "http://127.0.0.1:5000/account/create",

            json={

                "full_name":
                full_name,

                "phone":
                phone,

                "pin":
                pin,

                "account_number":
                account_number,

                "account_type":
                account_type
            }
        )

        data = response.json()

        success = data["success"]

        message = data["message"]

        # Account created successfully
        if success:

            dialog = CustomMessageBox(
                self,
                "Account Created",
                f"Bank account created successfully.\n\n"
                f"Account Number: {account_number}",
                "success"
            )

            self.wait_window(dialog)

            self.destroy()

        # Failed to create account
        else:

            dialog = CustomMessageBox(
                self,
                "Create Failed",
                message,
                "error"
            )

            self.wait_window(dialog)