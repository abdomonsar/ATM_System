import customtkinter as ctk

from ui.themes.colors import *
from ui.themes.fonts import *


class CustomInputField(ctk.CTkFrame):

    def __init__(

        self,
        parent,
        label_text,
        placeholder="",
        width=360,
        height=58,
        show=None

    ):

        super().__init__(

            parent,

            fg_color="transparent"
        )

        # Label
        self.label = ctk.CTkLabel(

            self,

            text=label_text,

            font=("Arial", 18, "bold"),

            text_color=TEXT_COLOR
        )

        self.label.pack(

            anchor="w",

            pady=(0, 10)
        )

        # Entry
        self.entry = ctk.CTkEntry(

            self,

            width=width,

            height=height,

            corner_radius=15,

            font=("Arial", 17),

            placeholder_text=placeholder,

            fg_color="#374151",

            border_width=2,

            border_color="#4B5563",

            text_color=TEXT_COLOR,

            show=show
        )

        self.entry.pack()

    # Get entry value
    def get(self):

        return self.entry.get()

    # Set entry value
    def set(
        self,
        value
    ):

        self.entry.delete(
            0,
            "end"
        )

        self.entry.insert(
            0,
            value
        )

    # Clear entry
    def clear(self):

        self.entry.delete(
            0,
            "end"
        )

    # Disable entry
    def disable(self):

        self.entry.configure(
            state="disabled"
        )

    # Enable entry
    def enable(self):

        self.entry.configure(
            state="normal"
        )

    # Configure entry
    def configure_entry(
        self,
        **kwargs
    ):

        self.entry.configure(
            **kwargs
        )