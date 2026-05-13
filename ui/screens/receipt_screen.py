import customtkinter as ctk

from datetime import datetime

from ui.themes import *
from ui.components import(
    CustomButton,
    CustomMessageBox,
    
)

from ui.base.base_toplevel import (
    BaseToplevel
)

class ReceiptScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        transaction_type,
        amount,
        balance,
        account_number
    ):

        super().__init__(parent=parent,
            title_text="Transaction Receipt",
            subtitle_text="",   
            width=950,
            height=690
        )
        
        # Generate transaction ID
        transaction_id = (
            f"TXN-"
            f"{datetime.now().strftime('%H%M%S')}"
        )

        # Current date and time
        transaction_date = (
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )
        )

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
            pady=25
        )

        # Receipt icon
        icon_label = ctk.CTkLabel(
            main_frame,
            text="🧾",
            font=("Arial", 65)
        )

        icon_label.pack(
            pady=(20, 5)
        )

        # Main title
        title = ctk.CTkLabel(
            main_frame,
            text="TRANSACTION RECEIPT",
            font=("Arial", 34, "bold"),
            text_color=TEXT_COLOR
        )

        title.pack(
            pady=(0, 8)
        )

        # Success label
        success_label = ctk.CTkLabel(
            main_frame,
            text="Transaction Completed Successfully",
            font=NORMAL_FONT,
            text_color=SUCCESS_COLOR
        )

        success_label.pack(
            pady=(0, 25)
        )

        # Receipt details
        details_frame = ctk.CTkFrame(
            main_frame,
            fg_color="#334155",
            corner_radius=20
        )

        details_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        # Configure grid
        details_frame.grid_columnconfigure(
            0,
            weight=1
        )

        details_frame.grid_columnconfigure(
            1,
            weight=1
        )

        # Receipt data
        receipt_items = [

            (
                "🆔 Transaction ID",
                transaction_id
            ),

            (
                "🏦 Account Number",
                account_number.upper()
            ),

            (
                "💳 Transaction Type",
                transaction_type
            ),

            (
                "💰 Amount",
                f"${float(amount):,.2f}"
            ),

            (
                "📊 Current Balance",
                f"${float(balance):,.2f}"
            ),

            (
                "📅 Date & Time",
                transaction_date
            ),

            (
                "✅ Status",
                "SUCCESS"
            )
        ]

        # Create receipt items
        row = 0
        column = 0

        for title, value in receipt_items:

            self.create_receipt_item(
                details_frame,
                row,
                column,
                title,
                value
            )

            column += 1

            if column > 1:

                column = 0
                row += 1

        # Buttons frame
        buttons_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        buttons_frame.pack(
            fill="x",
            pady=(25, 20),
            padx=10
        )

        buttons_frame.grid_columnconfigure(
            0,
            weight=1
        )

        buttons_frame.grid_columnconfigure(
            1,
            weight=1
        )

        # Print button
        print_button = CustomButton(
            buttons_frame,
            text="🖨 Print Receipt",
            command=self.print_receipt,
            width=360,
            height=60
        )

        print_button.grid(
            row=0,
            column=0,
            padx=10
        )

        # Close button
        close_button = CustomButton(
            buttons_frame,
            text="❌ Close",
            command=self.destroy,
            width=360,
            height=60,
            color=ERROR_COLOR
        )

        close_button.grid(
            row=0,
            column=1,
            padx=10
        )

    # Create receipt item
    def create_receipt_item(
        self,
        parent,
        row,
        column,
        title,
        value
    ):

        item_frame = ctk.CTkFrame(
            parent,
            fg_color="#475569",
            corner_radius=18,
            height=120
        )

        item_frame.grid(
            row=row,
            column=column,
            padx=14,
            pady=14,
            sticky="nsew"
        )

        item_frame.grid_propagate(False)

        # Title label
        title_label = ctk.CTkLabel(
            item_frame,
            text=title,
            font=("Arial", 16, "bold"),
            text_color="#CBD5E1"
        )

        title_label.pack(
            anchor="w",
            padx=18,
            pady=(18, 5)
        )

        # Value label
        value_label = ctk.CTkLabel(
            item_frame,
            text=value,
            font=("Arial", 24, "bold"),
            text_color=TEXT_COLOR
        )

        value_label.pack(
            anchor="w",
            padx=18,
            pady=(0, 18)
        )

    # Print receipt
    # Print receipt
    def print_receipt(self):

        dialog = CustomMessageBox(
            self,
            "Coming Soon",
            "Receipt printing feature "
            "will be added soon.",
            "info"
        )

        self.wait_window(dialog)