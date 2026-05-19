import customtkinter as ctk
import requests

from services.balance_service import (
    BalanceService
)

from ui.themes import *

from ui.components import (
    CustomInputField,
    CustomButton,
    CustomMessageBox
)

from ui.screens.receipt_screen import (
    ReceiptScreen
)

from ui.base.base_toplevel import (
    BaseToplevel
)


class DepositScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        account_number,
        refresh_callback
    ):

        super().__init__(
            parent=parent,
            title_text="Deposit Money",
            subtitle_text="Enter deposit amount",
            width=460,
            height=460
        )

        self.parent = parent

        # Save screen data
        self.account_number = (
            account_number
        )

        self.refresh_callback = (
            refresh_callback
        )

        # Amount input
        self.amount_input = (
            CustomInputField(
                self,
                label_text="Deposit Amount",
                placeholder="Enter deposit amount"
            )
        )

        self.amount_input.pack(
            pady=(20, 25)
        )

        # Deposit button
        deposit_button = (
            CustomButton(
                self,
                text="Deposit Money",
                command=self.deposit_money,
                width=320,
                height=60,
                color=SUCCESS_COLOR
            )
        )

        deposit_button.pack(
            pady=35
        )

    # Deposit money
    def deposit_money(self):

        # Get amount input
        amount = (
            self.amount_input.get()
        )

        # Validate empty input
        if not amount:

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "Please enter deposit amount.",
                "error"
            )

            self.wait_window(
                dialog
            )

            return

        try:

            # Convert amount to float
            amount = float(amount)

        except ValueError:

            dialog = CustomMessageBox(
                self,
                "Invalid Input",
                "Please enter a valid numeric amount.",
                "error"
            )

            self.wait_window(
                dialog
            )

            return

        # Send deposit request to API
        try:

            response = requests.post(

                "http://127.0.0.1:5000/deposit",

                json={

                    "account_number":
                    self.account_number,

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

            self.wait_window(
                dialog
            )

            return

        # Deposit success
        if data["success"]:

            dialog = CustomMessageBox(
                self,
                "Deposit Success",
                data["message"],
                "success"
            )

            self.wait_window(
                dialog
            )

            # Get updated balance
            new_balance = (
                BalanceService.get_balance(
                    self.account_number
                )
            )

            # Show receipt
            ReceiptScreen(
                self.parent,
                "DEPOSIT",
                amount,
                new_balance,
                self.account_number
            )

            # Refresh dashboard balance
            self.refresh_callback()

            # Close window
            self.destroy()

        # Deposit failed
        else:

            dialog = CustomMessageBox(
                self,
                "Deposit Failed",
                data["message"],
                "error"
            )

            self.wait_window(
                dialog
            )