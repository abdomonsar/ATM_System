from flask import (
    Blueprint,
    request,
    jsonify
)

from services.withdraw_service import (
    WithdrawService
)

withdraw_routes = Blueprint(
    'withdraw_routes',
    __name__
)


 
# Withdraw API
 
@withdraw_routes.route(
    '/withdraw',
    methods=['POST']
)
def withdraw():

    try:

        data = request.get_json()

        account_number = data.get(
            'account_number'
        )

        amount = data.get(
            'amount'
        )

        # Validation
        if not account_number or amount is None:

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

        # Withdraw Service
        success, message = (
            WithdrawService.withdraw(
                account_number,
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