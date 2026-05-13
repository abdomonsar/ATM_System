from ui.screens.deposit_screen import (
    DepositScreen
)

from ui.screens.withdraw_screen import (
    WithdrawScreen
)

from ui.screens.transfer_screen import (
    TransferScreen
)

from ui.screens.history_screen import (
    HistoryScreen
)

from ui.screens.profile_screen import (
    ProfileScreen
)

from ui.screens.wallet_screen import (
    WalletScreen
)

from ui.screens.remittance_screen import (
    RemittanceScreen
)
from ui.screens import CurrencyScreen

from ui.screens import CardScreen

 


def get_dashboard_buttons(screen):

    return [

        (
            "💰 Deposit",

            lambda:
            screen.open_screen(
                DepositScreen,
                screen.account_number,
                screen.refresh_balance
            ),

            0,
            0
        ),

        (
            "💸 Withdraw",

            lambda:
            screen.open_screen(
                WithdrawScreen,
                screen.account_number,
                screen.refresh_balance
            ),

            0,
            1
        ),

        (
            "🔄 Transfer",

            lambda:
            screen.open_screen(
                TransferScreen,
                screen.account_number,
                screen.refresh_balance
            ),

            0,
            2
        ),

        (
            "🧾 Transactions",

            lambda:
            screen.open_screen(
                HistoryScreen,
                screen.account_number
            ),

            1,
            0
        ),

        (
            "👤 Profile",

            lambda:
            screen.open_screen(
                ProfileScreen,
                screen.account_number
            ),

            1,
            1
        ),

        (
            "👛 Wallet",

            lambda:
            screen.open_screen(
                WalletScreen
            ),

            1,
            2
        ),

        (
            "💱 Remittance",

            lambda:
            screen.open_screen(
                RemittanceScreen,
                screen.account_number,
                screen.refresh_balance
            ),

            2,
            1
        ),
        (
            "💱 Currency",

                lambda:
                screen.open_screen(
                    CurrencyScreen
                ),

                2,
                2
            ),
            (
        "💳 Virtual Card",

        lambda:
        screen.open_screen(
            CardScreen,
            screen.account_number
        ),

        2,
        0
    ),
         
        
    ]