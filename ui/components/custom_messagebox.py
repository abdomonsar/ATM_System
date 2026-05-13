import customtkinter as ctk

import winsound

from ui.themes.colors import *
from ui.themes.fonts import *

from ui.components.custom_button import (
    CustomButton
)


class CustomMessageBox(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        title,
        message,
        message_type="info"
    ):

        super().__init__(parent)

        # Window settings
        self.title(title)

        self.resizable(False, False)

        self.configure(
            fg_color=BACKGROUND_COLOR
        )

        self.transient(parent)

        self.grab_set()

        self.focus()

        # Center window
        window_width = 430
        window_height = 360

        self.update_idletasks()

        screen_width = self.winfo_screenwidth()

        screen_height = self.winfo_screenheight()

        x = int(
            (screen_width / 2)
            - (window_width / 2)
        )

        y = int(
            (screen_height / 2)
            - (window_height / 2)
        )

        self.geometry(
            f"{window_width}x{window_height}+{x}+{y}"
        )

        # Message colors
        colors = {

            "success": SUCCESS_COLOR,

            "error": ERROR_COLOR,

            "warning": "#F59E0B",

            "info": SECONDARY_COLOR
        }

        # Message icons
        icons = {

            "success": "✅",

            "error": "❌",

            "warning": "⚠️",

            "info": "ℹ️"
        }

        selected_color = colors.get(
            message_type,
            SECONDARY_COLOR
        )

        selected_icon = icons.get(
            message_type,
            "ℹ️"
        )

        # Play notification sound
        self.play_sound(message_type)

        # Icon label
        icon_label = ctk.CTkLabel(
            self,
            text=selected_icon,
            font=("Arial", 42)
        )

        icon_label.pack(
            pady=(20, 5)
        )

        # Title label
        title_label = ctk.CTkLabel(
            self,
            text=title,
            font=SECTION_TITLE_FONT,
            text_color=selected_color
        )

        title_label.pack(
            pady=(5, 10)
        )

        # Message label
        message_label = ctk.CTkLabel(
            self,
            text=message,
            font=NORMAL_FONT,
            justify="center",
            wraplength=340,
            text_color=TEXT_COLOR
        )

        message_label.pack(
            pady=10,
            padx=20
        )

        # OK button
        ok_button = CustomButton(
            self,
            text="OK",
            command=self.destroy,
            width=180,
            height=50,
            color=selected_color
        )

        ok_button.pack(
            pady=(20, 30)
        )

    # Play message sound
    def play_sound(self, message_type):

        if message_type == "success":

            winsound.MessageBeep(
                winsound.MB_ICONASTERISK
            )

        elif message_type == "error":

            winsound.MessageBeep(
                winsound.MB_ICONHAND
            )

        elif message_type == "warning":

            winsound.MessageBeep(
                winsound.MB_ICONEXCLAMATION
            )

        else:

            winsound.MessageBeep()