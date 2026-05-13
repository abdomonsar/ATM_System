import customtkinter as ctk

from ui.themes import *
from ui.components import(
    CustomButton,
    CustomMessageBox,
    CustomInputField
)

 
from services.transfer_service import (
    TransferService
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

class TransferScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        account_number,
        refresh_callback
    ):

        super().__init__(parent, 
            title_text="Transfer Money",
            subtitle_text="Transfer money securely",        
            width=520,
            height=620
        )
        
        self.parent = parent

        # Save screen data
        self.account_number = account_number

        self.refresh_callback = refresh_callback

        
        # Receiver account input
        self.receiver_input= CustomInputField(
            self,
            label_text="Receiver Account",
            placeholder="Receiver account number",
            width=340,
            height=60
        )
        self.receiver_input.pack( 
                   pady=12
        )     
        # Transfer amount input
        self.amount_input = CustomInputField(
            self,
            label_text="Transfer Amount",
            placeholder="Enter transfer amount",
            width=340,
            height=60
        )
        self.amount_input.pack(
                pady=12
            )           
                                 

        # Transfer button
        transfer_button = CustomButton(
            self,
            text="Transfer Money",
            command=self.transfer_money,
            width=340,
            height=60
        )

        transfer_button.pack(
            pady=35
        )

    # Transfer money between accounts
    def transfer_money(self):

        receiver_account = (
            self.receiver_input.get()
        )

        amount = (
            self.amount_input.get()
        )

        # Validate empty fields
        if not receiver_account or not amount:

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "All fields are required.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Prevent self-transfer
        if receiver_account == self.account_number:

            dialog = CustomMessageBox(
                self,
                "Transfer Error",
                "You cannot transfer money "
                "to your own account.",
                "warning"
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

            # Execute transfer process
            success, message = (
                TransferService.transfer(
                    self.account_number,
                    receiver_account,
                    amount
                )
            )

            # Transfer completed successfully
            if success:

                dialog = CustomMessageBox(
                    self,
                    "Transfer Success",
                    message,
                    "success"
                )

                self.wait_window(dialog)
                
                new_balance = BalanceService.get_balance(
                    self.account_number 
                    )
                ReceiptScreen(
                    self.parent,    
                    "TRANSFER",
                    amount,
                    new_balance,
                    self.account_number
                )
                # Refresh dashboard data
                self.refresh_callback()

                # Close transfer window
                self.destroy()

            # Transfer failed
            else:

                dialog = CustomMessageBox(
                    self,
                    "Transfer Failed",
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