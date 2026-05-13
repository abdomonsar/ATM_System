import customtkinter as ctk

from ui.themes import *

from ui.components import (
    CustomButton,
    CustomMessageBox,
    CustomInputField
)

from ui.base.base_toplevel import (
    BaseToplevel
)

from services.reset_pin_service import (
    ResetPinService
)


class ResetPinScreen(BaseToplevel):

    def __init__(self, parent):

        super().__init__(
            parent=parent,
            title_text="RESET CUSTOMER PIN",
            subtitle_text=(
                "Search customer and reset PIN"
            ),
            width=760,
            height=760
        )

        self.grab_set()

        # =========================
        # Main Container
        # =========================
        self.content_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        self.content_frame.pack(
            fill="both",
            expand=True,
            pady=(10, 20)
        )

        # =========================
        # Account Number Input
        # =========================
        self.account_input = CustomInputField(

            self.content_frame,

            label_text="Account Number",

            placeholder="Enter account number",

            width=420,

            height=58
        )

        self.account_input.pack(
            pady=8
        )

        # =========================
        # Phone Number Input
        # =========================
        self.phone_input = CustomInputField(

            self.content_frame,

            label_text="Phone Number",

            placeholder="77XXXXXXX",

            width=420,

            height=58
        )

        self.phone_input.pack(
            pady=8
        )

        # =========================
        # Search Button
        # =========================
        search_button = CustomButton(
            self.content_frame,
            text="Search Account",
            command=self.search_account,
            width=420,
            height=58
        )

        search_button.pack(
            pady=(18, 10)
        )

        # =========================
        # Reset PIN Button
        # =========================
        self.reset_button = CustomButton(
            self.content_frame,
            text="Reset PIN",
            command=self.reset_pin,
            width=420,
            height=58,
            color=ERROR_COLOR
        )

        self.reset_button.configure(
            state="disabled"
        )

        self.reset_button.pack(
            pady=15
        )

        # =========================
        # Customer Info Frame
        # =========================
        self.info_frame = ctk.CTkFrame(
            self.content_frame,
            width=560,
            height=320,
            corner_radius=20,
            fg_color="#1E293B"
        )

        self.info_frame.pack_propagate(False)

        # Hide initially
        self.info_frame.pack_forget()

        # =========================
        # Customer Info Container
        # =========================
        self.info_container = ctk.CTkFrame(
            self.info_frame,
            fg_color="transparent"
        )

        self.info_container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        # =========================
        # Customer Name
        # =========================
        self.name_label = ctk.CTkLabel(
            self.info_container,
            text="",
            font=("Arial", 22, "bold"),
            text_color=TEXT_COLOR,
            anchor="w"
        )

        self.name_label.pack(
            fill="x",
            pady=(0, 12)
        )

        # =========================
        # Phone Number
        # =========================
        self.phone_label = ctk.CTkLabel(
            self.info_container,
            text="",
            font=NORMAL_FONT,
            text_color=TEXT_COLOR,
            anchor="w"
        )

        self.phone_label.pack(
            fill="x",
            pady=6
        )

        # =========================
        # Account Number
        # =========================
        self.account_label = ctk.CTkLabel(
            self.info_container,
            text="",
            font=NORMAL_FONT,
            text_color=TEXT_COLOR,
            anchor="w"
        )

        self.account_label.pack(
            fill="x",
            pady=6
        )

        # =========================
        # Account Type
        # =========================
        self.type_label = ctk.CTkLabel(
            self.info_container,
            text="",
            font=NORMAL_FONT,
            text_color=TEXT_COLOR,
            anchor="w"
        )

        self.type_label.pack(
            fill="x",
            pady=6
        )

        # =========================
        # Balance
        # =========================
        self.balance_label = ctk.CTkLabel(
            self.info_container,
            text="",
            font=("Arial", 24, "bold"),
            text_color=SUCCESS_COLOR,
            anchor="w"
        )

        self.balance_label.pack(
            fill="x",
            pady=(18, 0)
        )

    # =========================
    # Validate Yemen Phone Number
    # =========================
    def validate_phone_number(
        self,
        phone_number
    ):

        valid_prefixes = (
            "77",
            "71",
            "73",
            "78"
        )

        if not phone_number.isdigit():

            return False

        if len(phone_number) != 9:

            return False

        if not phone_number.startswith(
            valid_prefixes
        ):

            return False

        return True

    # =========================
    # Search Customer Account
    # =========================
    def search_account(self):

        account_number = (
            self.account_input.get().strip()
        )

        phone_number = (
            self.phone_input.get().strip()
        )

        # Validate Empty Fields
        if not account_number or not phone_number:

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "All fields are required.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Validate Phone Number
        if not self.validate_phone_number(
            phone_number
        ):

            dialog = CustomMessageBox(
                self,
                "Invalid Phone Number",
                (
                    "Phone number must contain "
                    "9 digits and start with "
                    "77, 71, 73, or 78."
                ),
                "error"
            )

            self.wait_window(dialog)

            return

        # Search Account
        account = (
            ResetPinService.search_account(
                account_number,
                phone_number
            )
        )

        # =========================
        # Account Found
        # =========================
        if account:

            self.name_label.configure(
                text=(
                    f"Customer Name: "
                    f"{account['full_name']}"
                )
            )

            self.phone_label.configure(
                text=(
                    f"Phone Number: "
                    f"{account['phone']}"
                )
            )

            self.account_label.configure(
                text=(
                    f"Account Number: "
                    f"{account['account_number']}"
                )
            )

            self.type_label.configure(
                text=(
                    f"Account Type: "
                    f"{account['account_type']}"
                )
            )

            self.balance_label.configure(
                text=(
                    f"Current Balance: "
                    f"${float(account['balance']):,.2f}"
                )
            )

            self.info_frame.pack(
                pady=(15, 10)
            )

            self.reset_button.configure(
                state="normal"
            )

        # =========================
        # Account Not Found
        # =========================
        else:

            self.info_frame.pack_forget()

            self.reset_button.configure(
                state="disabled"
            )

            dialog = CustomMessageBox(
                self,
                "Not Found",
                "No account found with provided data.",
                "error"
            )

            self.wait_window(dialog)

    # =========================
    # Reset Customer PIN
    # =========================
    def reset_pin(self):

        account_number = (
            self.account_input.get().strip()
        )

        phone_number = (
            self.phone_input.get().strip()
        )

        # Reset PIN
        success, message = (
            ResetPinService.reset_pin(
                account_number,
                phone_number
            )
        )

        # =========================
        # Success
        # =========================
        if success:

            dialog = CustomMessageBox(
                self,
                "PIN Reset Success",
                message,
                "success"
            )

            self.wait_window(dialog)

            self.destroy()

        # =========================
        # Failed
        # =========================
        else:

            dialog = CustomMessageBox(
                self,
                "Reset Failed",
                message,
                "error"
            )

            self.wait_window(dialog)