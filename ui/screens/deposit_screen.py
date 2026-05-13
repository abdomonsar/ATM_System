import customtkinter as ctk
from services.balance_service import BalanceService
from ui.themes import *
from ui.components import(
    CustomInputField,
    CustomButton,
    CustomMessageBox
)


from services.deposit_service import (
    DepositService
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
        self.account_number = account_number

        self.refresh_callback = refresh_callback

         
        # #subtitle and Amount Entry
        self.amount_input = CustomInputField(
            self,
            label_text="Deposit Amount",
            placeholder="Enter deposit amount",
             
        )
        self.amount_input.pack(
            pady=(20,25)
        )
        # Deposit button
        deposit_button = CustomButton(
            self,
            text="Deposit Money",
            command=self.deposit_money,
            width=320,
            height=60,
            color=SUCCESS_COLOR
        )

        deposit_button.pack(
            pady=35
        )

    # Deposit money into account
    def deposit_money(self):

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

            # Execute deposit process
            success, message = (
                DepositService.deposit(
                    self.account_number,
                    amount
                )
            )

            # Deposit completed successfully
            if success:

                dialog = CustomMessageBox(
                    self,
                    "Deposit Success",
                    message,
                    "success"
                )

                self.wait_window(dialog)
                
                new_balance = (
                    BalanceService.get_balance(
                        self.account_number
                    )
                )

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
                    message,
                    "error"
                )

                self.wait_window(dialog)

        # Invalid numeric input
        except ValueError:

            dialog = CustomMessageBox(
                self,
                "Invalid Input",
                "Please enter a valid numeric amount.",
                "error"
            )

            self.wait_window(dialog)