from ui.themes import *

import customtkinter as ctk

from ui.components import (
    CustomButton,
    CustomInputField,
    CustomMessageBox,
    CustomOptionMenu    
)

from ui.base.base_toplevel import (
    BaseToplevel
)

from services.currency_service import (
    CurrencyService
)


class CurrencyScreen(BaseToplevel):

    def __init__(self, parent):

        super().__init__(

            parent=parent,

            title_text="Currency Exchange",

            subtitle_text=(
                "Live currency rates "
                "and conversion"
            ),

            width=700,

            height=750
        )

        # Load rates
        self.rates = (
            CurrencyService.get_rates()
        )

        # API failed
        if not self.rates:

            dialog = CustomMessageBox(
                self,
                "API Error",
                "Failed to load currency rates.",
                "error"
            )

            self.wait_window(dialog)

            self.destroy()

            return

        # Main frame
        main_frame = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=20
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        # Currency selector
        self.currency_option = (
            ctk.CTkOptionMenu(

                main_frame,

                values=[
                    "SAR",
                    "EUR",
                    "AED",
                    "EGP"
                ],

                width=300,
                height=50
            )
        )

        self.currency_option.pack(
            pady=(40, 20)
        )

        # Amount input
        self.amount_input = (
            CustomInputField(

                main_frame,

                label_text="USD Amount",

                placeholder="Enter USD amount",

                width=300,

                height=55
            )
        )

        self.amount_input.pack(
            pady=20
        )

        # Convert button
        convert_button = (
            CustomButton(

                main_frame,

                text="Convert Currency",

                command=self.convert_currency,

                width=300,

                height=55
            )
        )

        convert_button.pack(
            pady=30
        )

        # Result label
        self.result_label = (
            ctk.CTkLabel(

                main_frame,

                text="",

                font=("Arial", 28, "bold"),

                text_color=TEXT_COLOR
            )
        )

        self.result_label.pack(
            pady=30
        )

    # Convert currency
    def convert_currency(self):

        amount = (
            self.amount_input
            .get()
            .strip()
        )

        # Validate amount
        if not amount:

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "Please enter amount.",
                "error"
            )

            self.wait_window(dialog)

            return

        try:

            amount = float(amount)

        except:

            dialog = CustomMessageBox(
                self,
                "Invalid Amount",
                "Amount must be numeric.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Selected currency
        currency = (
            self.currency_option.get()
        )

        # Get currency rate
        rate = (
            self.rates[currency]
        )

        # Convert amount
        result = (
            CurrencyService.convert_currency(
                amount,
                rate
            )
        )

        # Show result
        self.result_label.configure(

            text=(
                f"{amount} USD\n\n"
                f"= {result} {currency}"
            )
        )