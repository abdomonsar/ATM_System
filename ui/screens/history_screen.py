import customtkinter as ctk
import requests

from ui.themes import *

from ui.components.transaction_card import (
    TransactionCard
)

from ui.base.base_toplevel import (
    BaseToplevel
)


class HistoryScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        account_number
    ):

        super().__init__(
            parent=parent,
            title_text="Transaction History",
            subtitle_text="View your recent transactions",
            width=700,
            height=500
        )

        # Save account number
        self.account_number = (
            account_number
        )

        # Scrollable transactions frame
        scroll_frame = (
            ctk.CTkScrollableFrame(
                self,
                width=620,
                height=350,
                fg_color="transparent"
            )
        )

        scroll_frame.pack(
            pady=20
        )

        # Get transactions from API
        try:

            response = requests.get(

                f"http://127.0.0.1:5000/transactions/"
                f"{self.account_number}"
            )

            data = response.json()

        except Exception:

            error_label = ctk.CTkLabel(
                scroll_frame,
                text="Unable to connect to API server.",
                font=NORMAL_FONT,
                text_color=ERROR_COLOR
            )

            error_label.pack(
                pady=20
            )

            return

        # Validate API response
        if not data["success"]:

            error_label = ctk.CTkLabel(
                scroll_frame,
                text=data["message"],
                font=NORMAL_FONT,
                text_color=ERROR_COLOR
            )

            error_label.pack(
                pady=20
            )

            return

        # Extract transactions
        transactions = (
            data["transactions"]
        )

        # Display empty message
        if not transactions:

            empty_label = ctk.CTkLabel(
                scroll_frame,
                text="No transactions found.",
                font=NORMAL_FONT,
                text_color=TEXT_COLOR
            )

            empty_label.pack(
                pady=20
            )

            return

        # Display transactions
        for transaction in transactions:

            # Main transaction card
            transaction_card = (
                TransactionCard(
                    scroll_frame,
                    transaction["transaction_type"],
                    transaction["amount"]
                )
            )

            transaction_card.pack(
                fill="x",
                padx=10,
                pady=(10, 5)
            )

            # Additional details frame
            details_frame = (
                ctk.CTkFrame(
                    scroll_frame,
                    fg_color=CARD_COLOR,
                    corner_radius=15
                )
            )

            details_frame.pack(
                fill="x",
                padx=10,
                pady=(0, 10)
            )

            # Sender account
            sender_label = (
                ctk.CTkLabel(
                    details_frame,
                    text=(
                        f"Sender: "
                        f"{transaction['sender_account']}"
                    ),
                    font=SMALL_FONT,
                    text_color=TEXT_COLOR
                )
            )

            sender_label.pack(
                anchor="w",
                padx=20,
                pady=(15, 5)
            )

            # Receiver account
            receiver_label = (
                ctk.CTkLabel(
                    details_frame,
                    text=(
                        f"Receiver: "
                        f"{transaction['receiver_account']}"
                    ),
                    font=SMALL_FONT,
                    text_color=TEXT_COLOR
                )
            )

            receiver_label.pack(
                anchor="w",
                padx=20,
                pady=5
            )

            # Transaction date
            date_label = (
                ctk.CTkLabel(
                    details_frame,
                    text=(
                        f"Date: "
                        f"{transaction['transaction_date']}"
                    ),
                    font=SMALL_FONT,
                    text_color="#CBD5E1"
                )
            )

            date_label.pack(
                anchor="w",
                padx=20,
                pady=(5, 15)
            )