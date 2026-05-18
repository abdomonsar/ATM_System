from flask import (
    Blueprint,
    request,
    jsonify
)

from services.transfer_service import (
    TransferService
)

transfer_routes = Blueprint(
    'transfer_routes',
    __name__
)

 
# Transfer API
 
@transfer_routes.route(
    '/transfer',
    methods=['POST']
)
def transfer():

    try:

        data = request.get_json()

        sender_account = data.get(
            'sender_account'
        )

        receiver_account = data.get(
            'receiver_account'
        )

        amount = data.get(
            'amount'
        )

        # Validation
        if (
            not sender_account
            or not receiver_account
            or amount is None
        ):

            return jsonify({

                "success": False,

                "message":
                "All fields are required."

            }), 400

        # Convert Amount
        try:

            amount = float(amount)

        except:

            return jsonify({

                "success": False,

                "message":
                "Amount must be a number."

            }), 400

        # Transfer Service
        success, message = (
            TransferService.transfer(
                sender_account,
                receiver_account,
                amount
            )
        )

        # Failed
        if not success:

            return jsonify({

                "success": False,

                "message": message

            }), 400

        # Success
        return jsonify({

            "success": True,

            "message": message

        }), 200

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500