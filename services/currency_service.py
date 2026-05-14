import requests


class CurrencyService:

    API_URL = (
        "https://open.er-api.com/v6/latest/USD"
    )

    @staticmethod
    def get_rates():

        try:

            response = requests.get(
                CurrencyService.API_URL,
                timeout=10
            )

            data = response.json()

            # API failed
            if data["result"] != "success":

                return None

            return data[
                "rates"
            ]

        except Exception as error:

            print(
                f"Currency API Error: {error}"
            )

            return None

    @staticmethod
    def convert_currency(

        amount,

        rate

    ):

        return round(
            amount * rate,
            
            2
        )
       