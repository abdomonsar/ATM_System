import customtkinter as ctk

from ui.themes import *

from ui.components import (
    CustomButton,
    CustomMessageBox
)

from ui.base.base_toplevel import (
    BaseToplevel
)

from services.card_service import (
    CardService
)

from services.profile_service import (
    ProfileService
)


class CardScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        account_number
    ):

        super().__init__(

            parent=parent,

            title_text="Virtual Card",

            subtitle_text=(
                "Create and manage "
                "your digital ATM card"
            ),

            width=700,

            height=650
        )

        # Save account number
        self.account_number = (
            account_number
        )

        # Get profile data
        self.profile = (
            ProfileService.get_profile(
                account_number
            )
        )

        # Create / Load card
        success, result = (
            CardService.create_virtual_card(
                account_number
            )
        )

        # Failed
        if not success:

            dialog = CustomMessageBox(
                self,
                "Card Error",
                result,
                "error"
            )

            self.wait_window(dialog)

            self.destroy()

            return

        self.card_data = result

        # Main card frame
        card_frame = ctk.CTkFrame(

            self,

            width=550,

            height=300,

            corner_radius=25,

            fg_color="#2563EB"
        )

        card_frame.pack(
            pady=40
        )

        card_frame.pack_propagate(False)

        # Bank name
        bank_label = ctk.CTkLabel(

            card_frame,

            text="SMART ATM BANK",

            font=("Arial", 26, "bold"),

            text_color="white"
        )

        bank_label.pack(
            anchor="nw",
            padx=30,
            pady=(25, 10)
        )

        # Chip icon
        chip_label = ctk.CTkLabel(

            card_frame,

            text="💳",

            font=("Arial", 40)
        )

        chip_label.pack(
            anchor="w",
            padx=30
        )

        # Card number
        card_number_label = (
            ctk.CTkLabel(

                card_frame,

                text=(
                    self.card_data[
                        "card_number"
                    ]
                ),

                font=("Arial", 28, "bold"),

                text_color="white"
            )
        )

        card_number_label.pack(
            pady=(25, 20)
        )

        # Bottom info frame
        bottom_frame = ctk.CTkFrame(
            card_frame,
            fg_color="transparent"
        )

        bottom_frame.pack(
            fill="x",
            padx=30
        )

        # Card holder
        holder_frame = ctk.CTkFrame(
            bottom_frame,
            fg_color="transparent"
        )

        holder_frame.pack(
            side="left"
        )

        holder_title = ctk.CTkLabel(

            holder_frame,

            text="CARD HOLDER",

            font=("Arial", 12),

            text_color="#DBEAFE"
        )

        holder_title.pack(
            anchor="w"
        )

        holder_name = ctk.CTkLabel(

            holder_frame,

            text=(
                self.profile[
                    "full_name"
                ].upper()
            ),

            font=("Arial", 18, "bold"),

            text_color="white"
        )

        holder_name.pack(
            anchor="w"
        )

        # Expiry + CVV
        right_frame = ctk.CTkFrame(
            bottom_frame,
            fg_color="transparent"
        )

        right_frame.pack(
            side="right"
        )

        expiry_label = ctk.CTkLabel(

            right_frame,

            text=(
                f"EXP: "
                f"{self.card_data['expiry_date']}"
            ),

            font=("Arial", 16, "bold"),

            text_color="white"
        )

        expiry_label.pack(
            anchor="e"
        )

        cvv_label = ctk.CTkLabel(

            right_frame,

            text=(
                f"CVV: "
                f"{self.card_data['cvv']}"
            ),

            font=("Arial", 16, "bold"),

            text_color="white"
        )

        cvv_label.pack(
            anchor="e",
            pady=(10, 0)
        )

        # Create button
        close_button = CustomButton(

            self,

            text="Close",

            command=self.destroy,

            width=250,

            height=55
        )

        close_button.pack(
            pady=20
        )