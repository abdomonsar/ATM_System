import customtkinter as ctk
import requests

from ui.themes import *

from ui.components import (
    CustomButton,
    CustomMessageBox,
    CustomInputField,
    CustomOptionMenu
)

from services.transaction_service import (
    TransactionService
)

from ui.screens.receipt_screen import (
    ReceiptScreen
)

from ui.base.base_toplevel import (
    BaseToplevel
)


class RemittanceScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        account_number,
        refresh_callback
    ):

        super().__init__(
            parent=parent,
            title_text="Remittance Services",
            subtitle_text=(
                "Send and collect money transfers"
            ),
            width=950,
            height=860
        )

        # Save parent
        self.parent = parent

        self.account_number = account_number

        self.refresh_callback = refresh_callback

        # Main container
        main_frame = ctk.CTkFrame(
            self,
            fg_color="#1E293B",
            corner_radius=25
        )

        main_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(5, 15)
        )

        # Top buttons
        top_buttons_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        top_buttons_frame.pack(
            pady=(15, 15)
        )

        self.send_button = ctk.CTkButton(
            top_buttons_frame,

            text="Send Transfer",

            width=220,
            height=55,

            corner_radius=14,

            font=("Arial", 18, "bold"),

            fg_color="#2563EB",

            hover_color="#1D4ED8",

            command=self.show_send_form
        )

        self.send_button.grid(
            row=0,
            column=0,
            padx=10
        )

        self.collect_button = ctk.CTkButton(
            top_buttons_frame,

            text="Collect Transfer",

            width=220,
            height=55,

            corner_radius=14,

            font=("Arial", 18, "bold"),

            fg_color="#334155",

            hover_color="#475569",

            command=self.show_collect_form
        )

        self.collect_button.grid(
            row=0,
            column=1,
            padx=10
        )

        # Content frame
        self.content_frame = ctk.CTkFrame(
            main_frame,
            fg_color="transparent"
        )

        self.content_frame.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=10
        )

        # Default form
        self.show_send_form()

    # Validate person name
    def validate_name(
        self,
        name
    ):

        return all(

            char.isalpha()
            or char.isspace()

            for char in name
        )

    # Clear content
    def clear_content(self):

        for widget in self.content_frame.winfo_children():

            widget.destroy()

    # Show send transfer form
    def show_send_form(self):

        self.clear_content()

        self.send_button.configure(
            fg_color="#2563EB"
        )

        self.collect_button.configure(
            fg_color="#334155"
        )

        # Grid container
        grid_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color="transparent"
        )

        grid_frame.pack(
            pady=(10, 20)
        )

        # Network
        network_frame = ctk.CTkFrame(
            grid_frame,
            fg_color="transparent"
        )

        network_frame.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(0, 25)
        )

        network_label = ctk.CTkLabel(
            network_frame,
            text="Select Network",
            font=("Arial", 18, "bold"),
            text_color=TEXT_COLOR
        )

        network_label.pack(
            anchor="w",
            pady=(0, 10)
        )

        self.network_option = CustomOptionMenu(
            network_frame,

            values=[
                "Alhazmi",
                "Almontab",
                "Alamri"
            ],

            width=750
        )

        self.network_option.pack()

        # Sender account
        self.sender_input = CustomInputField(
            grid_frame,
            label_text="Sender Account",
            placeholder=self.account_number,
            width=360,
            height=58
        )

        self.sender_input.set(
            self.account_number
        )

        self.sender_input.disable()

        self.sender_input.grid(
            row=1,
            column=0,
            padx=15,
            pady=15
        )

        # Receiver name
        self.receiver_input = CustomInputField(
            grid_frame,
            label_text="Receiver Name",
            placeholder="Enter receiver name",
            width=360,
            height=58
        )

        self.receiver_input.grid(
            row=1,
            column=1,
            padx=15,
            pady=15
        )

        # Receiver phone
        self.phone_input = CustomInputField(
            grid_frame,
            label_text="Receiver Phone",
            placeholder="77XXXXXXX",
            width=360,
            height=58
        )

        self.phone_input.grid(
            row=2,
            column=0,
            padx=15,
            pady=15
        )

        # Amount
        self.amount_input = CustomInputField(
            grid_frame,
            label_text="Amount",
            placeholder="Enter transfer amount",
            width=360,
            height=58
        )

        self.amount_input.grid(
            row=2,
            column=1,
            padx=15,
            pady=15
        )

        # Process button
        process_button = CustomButton(
            self.content_frame,

            text="Send Transfer",

            command=self.process_send_transfer,

            width=750,
            height=62
        )

        process_button.pack(
            pady=(25, 10)
        )

    # Show collect transfer form
    def show_collect_form(self):

        self.clear_content()

        self.collect_button.configure(
            fg_color="#2563EB"
        )

        self.send_button.configure(
            fg_color="#334155"
        )

        # Grid container
        grid_frame = ctk.CTkFrame(
            self.content_frame,
            fg_color="transparent"
        )

        grid_frame.pack(
            pady=(10, 10)
        )

        # Transfer number
        self.transfer_input = CustomInputField(
            grid_frame,
            label_text="Transfer Number",
            placeholder="Enter transfer number",
            width=360,
            height=58
        )

        self.transfer_input.grid(
            row=0,
            column=0,
            columnspan=2,
            pady=(0, 25)
        )

        # Receiver name
        self.receiver_input = CustomInputField(
            grid_frame,
            label_text="Receiver Name",
            placeholder="Enter receiver name",
            width=360,
            height=58
        )

        self.receiver_input.grid(
            row=1,
            column=0,
            padx=15,
            pady=15
        )

        # Receiver phone
        self.phone_input = CustomInputField(
            grid_frame,
            label_text="Receiver Phone",
            placeholder="77XXXXXXX",
            width=360,
            height=58
        )

        self.phone_input.grid(
            row=1,
            column=1,
            padx=15,
            pady=15
        )

        # Amount
        self.amount_input = CustomInputField(
            grid_frame,
            label_text="Amount",
            placeholder="Enter transfer amount",
            width=360,
            height=58
        )

        self.amount_input.grid(
            row=2,
            column=0,
            columnspan=2,
            pady=15
        )

        # Process button
        process_button = CustomButton(
            self.content_frame,

            text="Collect Transfer",

            command=self.process_collect_transfer,

            width=750,
            height=62
        )

        process_button.pack(
            pady=(15, 5)
        )

    # Validate Yemen phone number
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

    # Process send transfer
    def process_send_transfer(self):

        sender_name = (
            self.sender_input.get()
        )

        receiver_name = (
            self.receiver_input.get().strip()
        )

        phone_number = (
            self.phone_input.get().strip()
        )

        amount = (
            self.amount_input.get().strip()
        )

        network_name = (
            self.network_option.get()
        )

        # Validate fields
        if (
            not sender_name
            or not receiver_name
            or not phone_number
            or not amount
        ):

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "Please complete all fields.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Validate receiver name
        if not self.validate_name(
            receiver_name
        ):

            dialog = CustomMessageBox(
                self,
                "Invalid Name",
                "Receiver name must contain letters only.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Validate phone number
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

        # Send remittance request to API
        try:

            response = requests.post(

                "http://127.0.0.1:5000/send-remittance",

                json={

                    "sender_name":
                    sender_name,

                    "receiver_name":
                    receiver_name,

                    "phone_number":
                    phone_number,

                    "network_name":
                    network_name,

                    "amount":
                    amount
                }
            )

            data = response.json()

        except Exception:

            dialog = CustomMessageBox(
                self,
                "Server Offline",
                "Unable to connect to API server.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Transfer failed
        if not data["success"]:

            dialog = CustomMessageBox(
                self,
                "Transfer Failed",
                data["message"],
                "error"
            )

            self.wait_window(dialog)

            return

        transfer_number = data[
            "transfer_number"
        ]

        # Add transaction
        TransactionService.add_transaction(
            self.account_number,
            transfer_number,
            "SEND REMITTANCE",
            amount
        )

        # Refresh dashboard
        self.refresh_callback()

        dialog = CustomMessageBox(
            self,
            "Transfer Sent",
            data["message"],
            "success"
        )

        self.wait_window(dialog)

        # Open receipt
        ReceiptScreen(
            self.parent,
            "SEND REMITTANCE",
            amount,
            amount,
            phone_number
        )

        self.destroy()

    # Process collect transfer
    def process_collect_transfer(self):

        transfer_number = (
            self.transfer_input.get().strip()
        )

        receiver_name = (
            self.receiver_input.get().strip()
        )

        phone_number = (
            self.phone_input.get().strip()
        )

        amount = (
            self.amount_input.get().strip()
        )

        # Validate fields
        if (
            not transfer_number
            or not receiver_name
            or not phone_number
            or not amount
        ):

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "Please complete all fields.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Validate receiver name
        if not self.validate_name(
            receiver_name
        ):

            dialog = CustomMessageBox(
                self,
                "Invalid Name",
                "Receiver name must contain letters only.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Validate phone number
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

        # Collect remittance request to API
        try:

            response = requests.post(

                "http://127.0.0.1:5000/collect-remittance",

                json={

                    "transfer_number":
                    transfer_number,

                    "receiver_name":
                    receiver_name,

                    "phone_number":
                    phone_number,

                    "amount":
                    amount
                }
            )

            data = response.json()

        except Exception:

            dialog = CustomMessageBox(
                self,
                "Server Offline",
                "Unable to connect to API server.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Collection failed
        if not data["success"]:

            dialog = CustomMessageBox(
                self,
                "Collection Failed",
                data["message"],
                "error"
            )

            self.wait_window(dialog)

            return

        remittance = data[
            "remittance"
        ]

        # Add transaction
        TransactionService.add_transaction(
            transfer_number,
            self.account_number,
            "COLLECT REMITTANCE",
            remittance["amount"]
        )

        # Refresh dashboard
        self.refresh_callback()

        dialog = CustomMessageBox(
            self,
            "Transfer Collected",
            data["message"],
            "success"
        )

        self.wait_window(dialog)

        # Open receipt
        ReceiptScreen(
            self.parent,
            "COLLECT REMITTANCE",
            remittance["amount"],
            remittance["amount"],
            phone_number
        )

        self.destroy()