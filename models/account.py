from abc import (
    ABC,
    abstractmethod
)


class Account(ABC):

    def __init__(
        self,
        user_id,
        account_number,
        balance=0.0,
        status="ACTIVE"
    ):

        self._user_id = user_id

        self._account_number = account_number

        self._balance = balance

        self._status = status

    # Get current account balance
    @property
    def balance(self):

        return self._balance

    # Get account number
    @property
    def account_number(self):

        return self._account_number

     

    # Return account type
    @abstractmethod
    def account_type(self):

        pass