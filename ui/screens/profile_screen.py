import customtkinter as ctk
import requests

from ui.themes import *

from ui.components.custom_button import (
    CustomButton
)

from ui.screens.change_pin_screen import (
    ChangePinScreen
)

from ui.base.base_toplevel import (
    BaseToplevel
)


class ProfileScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        account_number
    ):

        super().__init__(
            parent=parent,
            title_text="Profile",
            subtitle_text=(
                "View and manage your "
                "account information"
            ),
            width=1180,
            height=750
        )

        # Save parent window
        self.parent = parent

        # Save account number
        self.account_number = (
            account_number
        )

        # Get profile data from API
        try:

            response = requests.get(

                f"http://127.0.0.1:5000/profile/"
                f"{self.account_number}"
            )

            data = response.json()

        except Exception:

            error_label = ctk.CTkLabel(
                self,
                text="Unable to connect to API server.",
                font=TITLE_FONT,
                text_color=ERROR_COLOR
            )

            error_label.pack(
                pady=50
            )

            return

        # Validate API response
        if not data["success"]:

            error_label = ctk.CTkLabel(
                self,
                text=data["message"],
                font=TITLE_FONT,
                text_color=ERROR_COLOR
            )

            error_label.pack(
                pady=50
            )

            return

        # Save profile data
        self.profile_data = (
            data["profile"]
        )

        # Main container
        main_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(10, 25)
        )

        # Profile icon
        icon_label = ctk.CTkLabel(
            main_frame,
            text="👤",
            font=("Arial", 70)
        )

        icon_label.pack(
            pady=(0, 20)
        )

        # Cards container
        cards_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        cards_frame.pack(
            fill="both",
            expand=True
        )

        # Configure grid
        for i in range(3):

            cards_frame.grid_columnconfigure(
                i,
                weight=1
            )

        # Account status
        status = (
            "Active"
            if not self.profile_data["is_locked"]
            else "Locked"
        )

        # Profile cards
        profile_items = [

            (
                "👤",
                "Full Name",
                self.profile_data["full_name"]
            ),

            (
                "📱",
                "Phone Number",
                self.profile_data["phone"]
            ),

            (
                "🏦",
                "Account Number",
                self.profile_data["account_number"]
            ),

            (
                "💳",
                "Account Type",
                self.profile_data["account_type"]
            ),

            (
                "💰",
                "Current Balance",
                f"${float(self.profile_data['balance']):,.2f}"
            ),

            (
                "🔒",
                "Account Status",
                status
            )
        ]

        # Create cards dynamically
        row = 0
        column = 0

        for icon, title, value in profile_items:

            self.create_profile_card(
                cards_frame,
                row,
                column,
                icon,
                title,
                value
            )

            column += 1

            if column > 2:

                column = 0
                row += 1

        # Buttons frame
        buttons_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        buttons_frame.pack(
            fill="x",
            pady=(30, 10)
        )

        buttons_frame.grid_columnconfigure(
            0,
            weight=1
        )

        buttons_frame.grid_columnconfigure(
            1,
            weight=1
        )

        # Change PIN button
        change_pin_button = (
            CustomButton(
                buttons_frame,
                text="🔐 Change PIN",
                command=self.change_pin,
                width=420,
                height=60
            )
        )

        change_pin_button.grid(
            row=0,
            column=0,
            padx=10
        )

        # Back button
        back_button = (
            CustomButton(
                buttons_frame,
                text="⬅ Back",
                command=self.destroy,
                width=420,
                height=60,
                color=ERROR_COLOR
            )
        )

        back_button.grid(
            row=0,
            column=1,
            padx=10
        )

    # Create profile card
    def create_profile_card(
        self,
        parent,
        row,
        column,
        icon,
        title,
        value
    ):

        card = ctk.CTkFrame(
            parent,
            fg_color="#334155",
            corner_radius=20,
            height=180
        )

        card.grid(
            row=row,
            column=column,
            padx=15,
            pady=15,
            sticky="nsew"
        )

        card.grid_propagate(False)

        # Icon
        icon_label = ctk.CTkLabel(
            card,
            text=icon,
            font=("Arial", 38)
        )

        icon_label.pack(
            pady=(20, 10)
        )

        # Title
        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 18, "bold"),
            text_color="#CBD5E1"
        )

        title_label.pack()

        # Value
        value_label = ctk.CTkLabel(
            card,
            text=value,
            font=("Arial", 24, "bold"),
            text_color=TEXT_COLOR
        )

        value_label.pack(
            pady=(12, 0)
        )

    # Open change PIN screen
    def change_pin(self):

        ChangePinScreen(
            self.parent,
            self.account_number
        )