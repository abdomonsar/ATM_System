import customtkinter as ctk

from ui.themes import *
from ui.components import(
    CustomButton,
    CustomMessageBox,
    CustomInputField
)
 
from services.change_pin_service import (
    ChangePinService
)

from ui.base.base_toplevel import (
    BaseToplevel
)


class ChangePinScreen(BaseToplevel):

    def __init__(
        self,
        parent,
        account_number
    ):

        super().__init__(
            parent=parent,
            title_text="Change PIN",
            subtitle_text="Update your account security PIN",
            width=500,
            height=650
        )
        self.lift()

        self.attributes("-topmost", True)

        self.after(
            100,
            lambda: self.attributes(
                "-topmost",
                False
            )
        )

        # Save account number
        self.account_number = account_number

         
        # Current PIN input
        self.current_pin_input = CustomInputField(

            self,

            label_text="Current PIN",

            placeholder="Current PIN",

            width=320,

            height=55,

            show="*"

        )

        self.current_pin_input.pack(
            pady=12
        )

        # New PIN input
        self.new_pin_input = CustomInputField(

            self,

            label_text="New PIN",

            placeholder="New PIN",

            width=320,

            height=55,

            show="*"

        )

        self.new_pin_input.pack(
            pady=12
        )

        # Confirm PIN input
        self.confirm_pin_input = CustomInputField(

            self,

            label_text="Confirm New PIN",

            placeholder="Confirm New PIN",

            width=320,

            height=55,

            show="*"

        )

        self.confirm_pin_input.pack(
            pady=12
        )

        # Change PIN button
        change_button = CustomButton(
            self,
            text="Update PIN",
            command=self.change_pin,
            width=320
        )

        change_button.pack(
            pady=35
        )

    # Change customer PIN
    def change_pin(self):

        current_pin = (
            self.current_pin_input
            .get()
            .strip()
        )

        new_pin = (
            self.new_pin_input
            .get()
            .strip()
        )

        confirm_pin = (
            self.confirm_pin_input
            .get()
            .strip()
        )

        # Validate empty fields
        if (
            not current_pin
            or not new_pin
            or not confirm_pin
        ):

            dialog = CustomMessageBox(
                self,
                "Input Error",
                "All fields are required.",
                "error"
            )

            self.wait_window(dialog)

            return

        # Validate new PIN format
        if (
            len(new_pin) != 4
            or not new_pin.isdigit()
        ):

            dialog = CustomMessageBox(
                self,
                "Invalid PIN",
                "New PIN must contain 4 digits.",
                "warning"
            )

            self.wait_window(dialog)

            return

        # Validate PIN confirmation
        if new_pin != confirm_pin:

            dialog = CustomMessageBox(
                self,
                "PIN Error",
                "PIN confirmation does not match.",
                "warning"
            )

            self.wait_window(dialog)

            return

        # Change account PIN
        success, message = (
            ChangePinService.change_pin(
                self.account_number,
                current_pin,
                new_pin
            )
        )

        # PIN changed successfully
        if success:

            dialog = CustomMessageBox(
                self,
                "PIN Updated",
                message,
                "success"
            )

            self.wait_window(dialog)

            self.destroy()

        # Failed to update PIN
        else:

            dialog = CustomMessageBox(
                self,
                "Update Failed",
                message,
                "error"
            )

            self.wait_window(dialog)