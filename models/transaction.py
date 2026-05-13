class Transaction:

    def __init__(
        self,
        sender_account,
        receiver_account,
        transaction_type,
        amount
    ):

        self.sender_account = sender_account
        self.receiver_account = receiver_account
        self.transaction_type = transaction_type
        self.amount = amount

    def transaction_info(self):

        return {
            "Sender": self.sender_account,
            "Receiver": self.receiver_account,
            "Type": self.transaction_type,
            "Amount": self.amount
        }