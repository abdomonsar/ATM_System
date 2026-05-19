import customtkinter as ctk

from ui.screens.create_account_screen import CreateAccountScreen
from ui.screens.currency_screen import CurrencyScreen
from ui.screens.login_screen import LoginScreen
from ui.screens.reset_pin_screen import ResetPinScreen
from ui.screens.splash_screen import SplashScreen



# Application setupctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class ATMApp(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Smart ATM Banking System")
        
        self.geometry("1100x700")

        self.resizable(False, False)

        # Open the login screen
        # CreateAccountScreen(self)
        # LoginScreen(self)
        # ResetPinScreen(self)
        SplashScreen(self)
        # CurrencyScreen(self)


# Run the application
app = ATMApp()
# app.withdraw()
app.mainloop()