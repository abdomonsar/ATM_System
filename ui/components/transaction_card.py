import customtkinter as ctk

from ui.themes.colors import *
from ui.themes.fonts import *


class TransactionCard(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        transaction_type,
        amount
    ):

        super().__init__(
            parent,
            fg_color="#334155",
            corner_radius=15,
            border_width=1,
            border_color="#475569"
        )

        # Get transaction style
        color, icon = (
            self.get_transaction_style(
                transaction_type
            )
        )

        # Transaction text
        transaction_text = (
            f"{icon}   "
            f"{transaction_type}   |   "
            f"${float(amount):,.2f}"
        )

        # Transaction label
        transaction_label = ctk.CTkLabel(
            self,
            text=transaction_text,
            font=SMALL_BUTTON_FONT,
            text_color=color
        )

        transaction_label.pack(
            anchor="w",
            padx=20,
            pady=15
        )

    # Get transaction icon and color
    def get_transaction_style(
        self,
        transaction_type
    ):

        styles = {

            "DEPOSIT": (
                SUCCESS_COLOR,
                "💰"
            ),

            "WITHDRAW": (
                ERROR_COLOR,
                "💸"
            ),

            "TRANSFER": (
                SECONDARY_COLOR,
                "🔄"
            ),

            "SEND REMITTANCE": (
                "#F59E0B",
                "📤"
            ),

            "COLLECT REMITTANCE": (
                SUCCESS_COLOR,
                "📥"
            )
        }

        return styles.get(
            transaction_type,
            (
                TEXT_COLOR,
                "📄"
            )
        )