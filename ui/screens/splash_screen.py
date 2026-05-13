import customtkinter as ctk

from ui.themes.colors import *
from ui.themes.fonts import *

from ui.screens.login_screen import (
    LoginScreen
)


class SplashScreen(ctk.CTkFrame):

    def __init__(self, parent):

        super().__init__(
            parent,
            fg_color=BACKGROUND_COLOR
        )

        # Save parent window
        self.parent = parent

        # Show splash screen
        self.pack(
            fill="both",
            expand=True
        )

        # Logo icon
        logo = ctk.CTkLabel(
            self,
            text="🏦",
            font=("Arial", 90)
        )

        logo.pack(
            pady=(130, 15)
        )

        # Main title
        title = ctk.CTkLabel(
            self,
            text="SMART ATM",
            font=("Arial", 42, "bold"),
            text_color=TEXT_COLOR
        )

        title.pack(
            pady=(0, 15)
        )

        # Subtitle
        subtitle = ctk.CTkLabel(
            self,
            text="Secure Banking System",
            font=NORMAL_FONT,
            text_color="#94A3B8"
        )

        subtitle.pack(
            pady=(0, 50)
        )

        # Loading status text
        self.loading_label = ctk.CTkLabel(
            self,
            text="Initializing Secure System...",
            font=SMALL_BUTTON_FONT,
            text_color="#CBD5E1"
        )

        self.loading_label.pack(
            pady=(0, 20)
        )

        # Progress bar
        self.progress = ctk.CTkProgressBar(
            self,
            width=320,
            height=16,
            corner_radius=20,
            progress_color=SECONDARY_COLOR
        )

        self.progress.pack(
            pady=(0, 40)
        )

        self.progress.set(0)

        # Footer text
        footer = ctk.CTkLabel(
            self,
            text="Powered By AbdulMajeed Munasser",
            font=SMALL_FONT,
            text_color="#64748B"
        )

        footer.pack(
            side="bottom",
            pady=35
        )

        # Start loading animation
        self.current_progress = 0

        self.animate_loading()

    # Animate splash loading
    def animate_loading(self):

        self.current_progress += 0.02

        self.progress.set(
            self.current_progress
        )

        # Update loading messages
        if self.current_progress < 0.30:

            self.loading_label.configure(
                text="Initializing Secure System..."
            )

        elif self.current_progress < 0.60:

            self.loading_label.configure(
                text="Connecting To Banking Database..."
            )

        elif self.current_progress < 0.90:

            self.loading_label.configure(
                text="Loading ATM Services..."
            )

        else:

            self.loading_label.configure(
                text="Launching Smart ATM..."
            )

        # Open login screen after loading
        if self.current_progress >= 1:

            self.open_login()

        else:

            self.after(
                50,
                self.animate_loading
            )

    # Open login screen
    def open_login(self):

        # Close splash screen
        self.destroy()

        # Launch login screen
        LoginScreen(
            self.parent
        )