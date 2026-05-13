import customtkinter as ctk

from ui.themes import *
from ui.components import(
    CustomButton,
    CustomMessageBox,
    CustomInputField
)

from services.wallet_service import (
    WalletService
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
        self.operation_option = ctk.CTkOptionMenu(
            main_frame,

            values=[
                "Deposit",
                "Withdraw"
            ],

            width=560,
            height=58,

            corner_radius=14,

            font=("Arial", 18),

            dropdown_font=("Arial", 16),

            fg_color="#2563EB",

            button_color="#1D4ED8",

            button_hover_color="#1E40AF",

            dropdown_fg_color="#334155",

            dropdown_hover_color="#475569",

            dropdown_text_color=TEXT_COLOR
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
        self.wallet_option = ctk.CTkOptionMenu(
            main_frame,

            values=[
                "Flousak",
                "Jawali",
                "Nagaz"
            ],

            width=560,
            height=58,

            corner_radius=14,

            font=("Arial", 18),

            dropdown_font=("Arial", 16),

            fg_color="#2563EB",

            button_color="#1D4ED8",

            button_hover_color="#1E40AF",

            dropdown_fg_color="#334155",

            dropdown_hover_color="#475569",

            dropdown_text_color=TEXT_COLOR
        )

        self.wallet_option.pack(
            pady=(0, 25)
        )

        #phone number input
        self.phone_input = CustomInputField(
            main_frame, 
            label_text="Phone Number",
            placeholder="Enter wallet phone number",
            width=560,
            height=60
        )
        self.phone_input.pack(
            pady=(0, 25)    
        )

         
 
        # Amount input
        self.amount_input = CustomInputField(
            main_frame,
            label_text="Amount",
            placeholder="Enter transaction amount",
            width=560,
            height=60
        )
        self.amount_input.pack(
            pady=(0, 35)
        )

        # Process button
        process_button = CustomButton(
            main_frame,
            text="Process Wallet Transaction",
            command=self.process_transaction,
            width=560,
            height=62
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

        # Process deposit
        if operation == "Deposit":

            success, message = (
                WalletService.deposit_to_wallet(
                    wallet_name,
                    phone_number,
                    amount
                )
            )

            transaction_type = (
                "WALLET DEPOSIT"
            )

        # Process withdraw
        else:

            success, message = (
                WalletService.withdraw_from_wallet(
                    wallet_name,
                    phone_number,
                    amount
                )
            )

            transaction_type = (
                "WALLET WITHDRAW"
            )

        # Transaction failed
        if not success:

            dialog = CustomMessageBox(
                self,
                "Transaction Failed",
                message,
                "error"
            )

            self.wait_window(dialog)

            return

        # Success message
        dialog = CustomMessageBox(
            self,
            "Success",
            message,
            "success"
        )

        self.wait_window(dialog)

        # Get updated wallet balance
        new_balance = (
            WalletService.get_wallet_balance(
                wallet_name,
                phone_number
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