import customtkinter as ctk

from ui.themes.colors import *


class CustomButton(ctk.CTkButton):

    def __init__(

        self,
        parent,
        text,
        command,
        width=220,
        height=60,
        color=SECONDARY_COLOR

    ):

        super().__init__(

            parent,

            text=text,

            command=command,

            width=width,

            height=height,

            corner_radius=15,

            font=("Arial", 18, "bold"),

            fg_color=color,

            hover_color=PRIMARY_COLOR
        )