import customtkinter as ctk

from ui.themes import *


class CustomOptionMenu(ctk.CTkOptionMenu):

    def __init__(
        self,
        parent,
        values,
        width=560,
        height=58,
        **kwargs
    ):

        super().__init__(
            parent,

            values=values,

            width=width,
            height=height,

            corner_radius=14,

            font=("Arial", 18),

            dropdown_font=("Arial", 16),

            fg_color="#2563EB",

            button_color="#1D4ED8",

            button_hover_color="#1E40AF",

            dropdown_fg_color="#334155",

            dropdown_hover_color="#475569",

            dropdown_text_color=TEXT_COLOR,

            **kwargs
        )