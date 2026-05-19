import customtkinter as ctk
import requests

from ui.themes import *

from ui.components import (
    CustomButton,
    CustomMessageBox,
    CustomInputField
)

from ui.screens.receipt_screen import (
    ReceiptScreen
)

from services.balance_service import (
    BalanceService
)

from ui.base.base_toplevel import (
    BaseToplevel
)


class WithdrawScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        account_number,
        refresh_callback
    ):

        super().__init__(
            parent,
            title_text="Quick Withdraw",
            subtitle_text="Choose a quick amount",
            width=520,
            height=800
        )

        self.parent = parent

        # Save screen data
        self.account_number = (
            account_number
        )

        self.refresh_callback = (
            refresh_callback
        )

        # Quick withdraw buttons frame
        quick_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        quick_frame.pack(
            pady=10
        )

        # Quick withdraw amounts
        amounts = [100, 200, 500, 1000]

        for index, amount in enumerate(amounts):

            button = CustomButton(
                quick_frame,
                text=f"${amount}",
                command=lambda value=amount:
                self.process_withdraw(value),
                width=170,
                height=75
            )

            button.grid(
                row=index // 2,
                column=index % 2,
                padx=12,
                pady=12
            )

        # Separator
        separator = ctk.CTkLabel(
            self,
            text="──────── OR ────────",
            font=NORMAL_FONT,
            text_color="#64748B"
        )

        separator.pack(
            pady=30
        )

        # Custom withdraw title
        custom_label = ctk.CTkLabel(
            self,
            text="Custom Withdraw Amount",
            font=SECTION_TITLE_FONT,
            text_color=TEXT_COLOR
        )

        custom_label.pack(
            pady=(0, 20)
        )

        # Amount input
        self.amount_input = (
            CustomInputField(
                self,
                label_text="Withdraw Amount",
                placeholder="Enter custom amount",
                width=320,
                height=60
            )
        )

        self.amount_input.pack(
            pady=10
        )

        # Withdraw button
        withdraw_button = (
            CustomButton(
                self,
                text="Withdraw Money",
                command=self.withdraw_money,
                width=320,
                height=60,
                color=ERROR_COLOR
            )
        )

        withdraw_button.pack(
            pady=35
        )

    # Withdraw custom amount
    def withdraw_money(self):

        amount = (
            self.amount_input.get()
        )

        # Validate empty input
        if not amount:

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "Please enter withdraw amount.",
                "error"
            )

            self.wait_window(dialog)

            return

        try:

            # Convert amount to float
            amount = float(amount)

            # Validate amount value
            if amount <= 0:

                dialog = CustomMessageBox(
                    self,
                    "Invalid Amount",
                    "Amount must be greater than zero.",
                    "warning"
                )

                self.wait_window(dialog)

                return

            # Process withdraw
            self.process_withdraw(amount)

        # Invalid numeric input
        except ValueError:

            dialog = CustomMessageBox(
                self,
                "Invalid Input",
                "Please enter a valid numeric amount.",
                "error"
            )

            self.wait_window(dialog)

    # Execute withdraw process
    def process_withdraw(self, amount):

        # Send withdraw request to API
        try:

            response = requests.post(

                "http://127.0.0.1:5000/withdraw",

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

            self.wait_window(dialog)

            return

        # Withdraw success
        if data["success"]:

            dialog = CustomMessageBox(
                self,
                "Withdraw Success",
                data["message"],
                "success"
            )

            self.wait_window(dialog)

            # Get updated balance
            new_balance = (
                BalanceService.get_balance(
                    self.account_number
                )
            )

            # Open receipt screen
            ReceiptScreen(
                self.parent,
                "WITHDRAW",
                amount,
                new_balance,
                self.account_number
            )

            # Refresh dashboard data
            self.refresh_callback()

            # Close withdraw window
            self.destroy()

        # Withdraw failed
        else:

            dialog = CustomMessageBox(
                self,
                "Withdraw Failed",
                data["message"],
                "error"
            )

            self.wait_window(dialog)