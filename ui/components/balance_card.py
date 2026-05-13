import customtkinter as ctk

from ui.themes.colors import *
from ui.themes.fonts import *

from services.balance_service import (
    BalanceService
)


class BalanceCard(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        account_number
    ):

        super().__init__(
            parent,
            width=500,
            height=220,
            fg_color=CARD_COLOR,
            corner_radius=25,
            border_width=2,
            border_color="#334155"
        )

        # Save account number
        self.account_number = account_number

        # Prevent frame shrinking
        self.pack_propagate(False)

        # Load account balance
        balance = self.get_balance()

        # Balance title
        balance_title = ctk.CTkLabel(
            self,
            text="Current Balance",
            font=SECTION_TITLE_FONT,
            text_color=TEXT_COLOR
        )

        balance_title.pack(
            pady=(35, 20)
        )

        # Balance amount label
        self.balance_label = ctk.CTkLabel(
            self,
            text=f"${balance:,.2f}",
            font=BALANCE_FONT,
            text_color=SUCCESS_COLOR
        )

        self.balance_label.pack(
            pady=(0, 35)
        )

    # Get account balance
    def get_balance(self):

        balance = BalanceService.get_balance(
            self.account_number
        )

        # Prevent invalid balance values
        if balance is None:

            return 0.0

        return balance

    # Refresh displayed balance
    def refresh_balance(self):

        balance = self.get_balance()

        self.balance_label.configure(
            text=f"${balance:,.2f}"
        )