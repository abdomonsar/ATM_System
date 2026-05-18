from flask import Flask
from flask_cors import CORS


# Import Blueprints


from api.routes.auth_routes import (
    auth_routes
)

from api.routes.deposit_routes import (
    deposit_routes
)

from api.routes.withdraw_routes import (
    withdraw_routes
)

from api.routes.transfer_routes import (
    transfer_routes
)

from api.routes.remittance_routes import (
    remittance_routes
)

from api.routes.wallet_routes import (
    wallet_routes
)

from api.routes.account_routes import (
    account_routes
)

from api.routes.transaction_routes import (
    transaction_routes
)

from api.routes.profile_routes import (
    profile_routes
)

from api.routes.reset_pin_routes import (
    reset_pin_routes
)

from api.routes.change_pin_routes import (
    change_pin_routes
)



# Create Flask App


app = Flask(__name__)

CORS(app)



# Blueprints List


blueprints = [

    auth_routes,

    deposit_routes,

    withdraw_routes,

    transfer_routes,

    remittance_routes,

    wallet_routes,

    account_routes,

    transaction_routes,

    profile_routes,

    reset_pin_routes,

    change_pin_routes

]



# Register Blueprints


for blueprint in blueprints:

    app.register_blueprint(
        blueprint
    )



# Home Route


@app.route('/')
def home():

    return "SMART ATM API WORKING"



# Run Server


if __name__ == '__main__':

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )