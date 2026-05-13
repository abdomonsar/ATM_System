import customtkinter as ctk

from ui.themes.colors import *
from ui.themes.fonts import *


class BaseToplevel(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        title_text,
        subtitle_text,
        width=500,
        height=650
    ):

        super().__init__(parent)

        # Window settings
        self.title(title_text)

        self.configure(
            fg_color=BACKGROUND_COLOR
        )

        self.resizable(False, False)

        self.transient(parent)

        self.focus()

        # Center window
        screen_width = (
            self.winfo_screenwidth()
        )

        screen_height = (
            self.winfo_screenheight()
        )

        x = int(
            (screen_width / 2)
            - (width / 2)
        )

        y = int(
            (screen_height / 2)
            - (height / 2)
        )

        self.geometry(
            f"{width}x{height}+{x}+{y}"
        )

        # Main title
        title = ctk.CTkLabel(
            self,
            text=title_text.upper(),
            font=TITLE_FONT,
            text_color=TEXT_COLOR
        )

        title.pack(
            pady=(35, 20)
        )

        # Subtitle
        subtitle = ctk.CTkLabel(
            self,
            text=subtitle_text,
            font=NORMAL_FONT,
            text_color="#94A3B8"
        )

        subtitle.pack(
            pady=(0, 30)
        )