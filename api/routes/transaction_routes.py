from flask import (
    Blueprint,
    jsonify
)

from services.transaction_service import (
    TransactionService
)

transaction_routes = Blueprint(
    'transaction_routes',
    __name__
)


 
# Get All Transactions API
 
@transaction_routes.route(
    '/transactions/<account_number>',
    methods=['GET']
)
def get_transactions(
    account_number
):

    try:

         # Validation
        
        if not account_number:

            return jsonify({

                "success": False,

                "message":
                "Account number is required."

            }), 400

        
        # Get Transactions
       
        transactions = (
            TransactionService.get_transactions(
                account_number
            )
        )

        
        # No Transactions
     
        if not transactions:

            return jsonify({

                "success": False,

                "message":
                "No transactions found.",

                "transactions": []

            }), 404

       
        # Success
        
        return jsonify({

            "success": True,

            "message":
            "Transactions retrieved successfully.",

            "transactions":
            transactions

        }), 200

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500


 
# Get Recent Transactions API
 
@transaction_routes.route(
    '/transactions/recent/<account_number>',
    methods=['GET']
)
def get_recent_transactions(
    account_number
):

    try:

        
        # Validation
       
        if not account_number:

            return jsonify({

                "success": False,

                "message":
                "Account number is required."

            }), 400

        
        # Get Recent Transactions
        
        transactions = (
            TransactionService.get_recent_transactions(
                account_number
            )
        )

        
        # No Transactions
        
        if not transactions:

            return jsonify({

                "success": False,

                "message":
                "No recent transactions found.",

                "transactions": []

            }), 404

       
        # Success
       
        return jsonify({

            "success": True,

            "message":
            "Recent transactions retrieved successfully.",

            "transactions":
            transactions

        }), 200

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500