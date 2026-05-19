import customtkinter as ctk
import requests

from ui.themes import *

from ui.components import (
    CustomButton,
    CustomMessageBox,
    CustomInputField,
    CustomOptionMenu
)

from ui.screens.receipt_screen import (
    ReceiptScreen
)

from ui.base.base_toplevel import (
    BaseToplevel
)


class WalletScreen(BaseToplevel):

    def __init__(
        self,
        parent
    ):

        super().__init__(
            parent,
            title_text="Wallet Services",
            subtitle_text=(
                "Deposit and withdraw "
                "using wallet accounts"
            ),
            width=720,
            height=820
        )

        # Save parent
        self.parent = parent

        # Scrollable main container
        main_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="#1E293B",
            corner_radius=25
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(10, 25)
        )

        # Section title
        operation_label = ctk.CTkLabel(
            main_frame,
            text="Select Operation",
            font=("Arial", 20, "bold"),
            text_color=TEXT_COLOR
        )

        operation_label.pack(
            anchor="w",
            padx=30,
            pady=(35, 12)
        )

        # Operation selector
        self.operation_option = (
            CustomOptionMenu(
                main_frame,

                values=[
                    "Deposit",
                    "Withdraw"
                ]
            )
        )

        self.operation_option.pack(
            pady=(0, 20)
        )

        # Wallet section
        wallet_label = ctk.CTkLabel(
            main_frame,
            text="Select Wallet",
            font=("Arial", 20, "bold"),
            text_color=TEXT_COLOR
        )

        wallet_label.pack(
            anchor="w",
            padx=30,
            pady=(15, 12)
        )

        # Wallet selector
        self.wallet_option = (
            CustomOptionMenu(
                main_frame,

                values=[
                    "Flousak",
                    "Jawali",
                    "Nagaz"
                ]
            )
        )

        self.wallet_option.pack(
            pady=(0, 25)
        )

        # Phone number input
        self.phone_input = (
            CustomInputField(
                main_frame,
                label_text="Phone Number",
                placeholder="Enter wallet phone number",
                width=560,
                height=60
            )
        )

        self.phone_input.pack(
            pady=(0, 25)
        )

        # Amount input
        self.amount_input = (
            CustomInputField(
                main_frame,
                label_text="Amount",
                placeholder="Enter transaction amount",
                width=560,
                height=60
            )
        )

        self.amount_input.pack(
            pady=(0, 35)
        )

        # Process button
        process_button = (
            CustomButton(
                main_frame,
                text="Process Wallet Transaction",
                command=self.process_transaction,
                width=560,
                height=62
            )
        )

        process_button.pack(
            pady=(10, 30)
        )

    # Process wallet transaction
    def process_transaction(self):

        operation = (
            self.operation_option.get()
        )

        wallet_name = (
            self.wallet_option.get()
        )

        phone_number = (
            self.phone_input.get()
        )

        amount = (
            self.amount_input.get()
        )

        # Validate empty fields
        if (
            not phone_number
            or not amount
        ):

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "All fields are required.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Validate amount
        try:

            amount = float(amount)

            if amount <= 0:

                raise ValueError

        except:

            dialog = CustomMessageBox(
                self,
                "Invalid Amount",
                "Please enter a valid amount.",
                "warning"
            )

            self.wait_window(dialog)

            return

        # Deposit API
        if operation == "Deposit":

            api_url = (
                "http://127.0.0.1:5000/wallet/deposit"
            )

            transaction_type = (
                "WALLET DEPOSIT"
            )

        # Withdraw API
        else:

            api_url = (
                "http://127.0.0.1:5000/wallet/withdraw"
            )

            transaction_type = (
                "WALLET WITHDRAW"
            )

        # Send wallet request to API
        try:

            response = requests.post(

                api_url,

                json={

                    "wallet_name":
                    wallet_name,

                    "phone_number":
                    phone_number,

                    "amount":
                    amount
                }
            )

            data = response.json()

        except Exception:

            dialog = CustomMessageBox(
                self,
                "Server Offline",
                "Unable to connect to API server.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Transaction failed
        if not data["success"]:

            dialog = CustomMessageBox(
                self,
                "Transaction Failed",
                data["message"],
                "error"
            )

            self.wait_window(dialog)

            return

        # Success message
        dialog = CustomMessageBox(
            self,
            "Success",
            data["message"],
            "success"
        )

        self.wait_window(dialog)

        # Extract balance from response
        message_lines = (
            data["message"].split("\n")
        )

        balance_line = (
            message_lines[-1]
        )

        new_balance = (
            balance_line.replace(
                "Current Balance: $",
                ""
            )
        )

        # Open receipt screen
        ReceiptScreen(
            self.parent,
            transaction_type,
            amount,
            new_balance,
            phone_number
        )

        self.destroy()