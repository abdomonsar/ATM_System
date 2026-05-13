import customtkinter as ctk

from ui.themes import *
from ui.components import *
from ui.screens import (
    DepositScreen,
    WithdrawScreen,
    TransferScreen,
    HistoryScreen,
    ProfileScreen,
    WalletScreen,
    RemittanceScreen
)

from services.transaction_service import (
    TransactionService
)

from ui.config.dashboard_buttons import (
    get_dashboard_buttons
)


class DashboardScreen(ctk.CTkScrollableFrame):

    def __init__(
        self,
        parent,
        account_number
    ):

        super().__init__(
            parent,
            fg_color=BACKGROUND_COLOR
        )

        # Save screen data
        self.parent = parent

        self.account_number = account_number

        # Show dashboard
        self.pack(
            fill="both",
            expand=True
        )

        # Main title
        title = ctk.CTkLabel(
            self,
            text="SMART ATM SYSTEM",
            font=TITLE_FONT,
            text_color=TEXT_COLOR
        )

        title.pack(
            pady=(25, 15)
        )

        # Welcome text
        welcome_label = ctk.CTkLabel(
            self,
            text=(
                f"Welcome Back 👋 | "
                f"{account_number}"
            ),
            font=NORMAL_FONT,
            text_color=TEXT_COLOR
        )

        welcome_label.pack(
            pady=10
        )

        # Balance card
        self.balance_card = BalanceCard(
            self,
            self.account_number
        )

        self.balance_card.pack(
            pady=25
        )

        # Action buttons
        self.create_action_buttons()

        # Recent transactions
        self.create_recent_transactions()

    # Create dashboard action buttons
    def create_action_buttons(self):

        buttons_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        buttons_frame.pack(
            pady=20
        )

        buttons = get_dashboard_buttons(
        self
        )
        # Create buttons dynamically
        for text, command, row, column in buttons:

            button = CustomButton(
                buttons_frame,
                text=text,
                command=command
            )

            button.grid(
                row=row,
                column=column,
                padx=15,
                pady=15
            )

        # Logout button
        logout_button = CustomButton(
            self,
            text="Logout",
            command=self.logout,
            height=50,
            color=ERROR_COLOR
        )

        logout_button.pack(
            pady=20
        )

    # Create recent transactions section
    def create_recent_transactions(self):

        recent_label = ctk.CTkLabel(
            self,
            text="Recent Transactions",
            font=SECTION_TITLE_FONT,
            text_color=TEXT_COLOR
        )

        recent_label.pack(
            pady=(30, 15)
        )

        self.recent_frame = ctk.CTkFrame(
            self,
            width=750,
            height=250,
            fg_color=CARD_COLOR,
            corner_radius=20
        )

        self.recent_frame.pack(
            pady=10,
            padx=20,
            fill="x"
        )

        # Prevent frame shrinking
        self.recent_frame.pack_propagate(False)

        # Load transactions
        self.update_recent_transactions()

    # Update recent transactions
    def update_recent_transactions(self):

        # Clear old transaction widgets
        for widget in self.recent_frame.winfo_children():

            widget.destroy()

        # Get recent transactions
        transactions = (
            TransactionService.get_recent_transactions(
                self.account_number
            )
        )

        # Show empty message
        if not transactions:

            empty_label = ctk.CTkLabel(
                self.recent_frame,
                text="No recent transactions found.",
                font=NORMAL_FONT,
                text_color="#CBD5E1"
            )

            empty_label.place(
                relx=0.5,
                rely=0.5,
                anchor="center"
            )

            return

        # Display transactions
        for transaction in transactions:

            transaction_card = TransactionCard(
                self.recent_frame,
                transaction["transaction_type"],
                transaction["amount"]
            )

            transaction_card.pack(
                fill="x",
                padx=15,
                pady=8
            )

    # Refresh dashboard data
    def refresh_balance(self):

        # Refresh balance card
        self.balance_card.refresh_balance()

        # Refresh transactions
        self.update_recent_transactions()

    

    # Logout current user
    def logout(self):

        dialog = CustomMessageBox(
            self,
            "Goodbye",
            (
                "Thank you for using "
                "Smart ATM System.\n\n"
                "Have a great day!"
            ),
            "info"
        )

        self.wait_window(dialog)

        # Destroy dashboard
        self.destroy()

        # Remove old widgets
        for widget in self.parent.winfo_children():

            widget.destroy()

        # Return to login screen
        from ui.screens.login_screen import (
            LoginScreen
        )

        LoginScreen(self.parent)
     # Open any screen dynamically
        
    def open_screen(

        self,

        screen_class,

        *args

    ):

        screen_class(
            self,
            *args
        )    