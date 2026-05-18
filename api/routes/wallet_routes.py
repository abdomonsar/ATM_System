from flask import (
    Blueprint,
    request,
    jsonify
)

from services.wallet_service import (
    WalletService
)

wallet_routes = Blueprint(
    'wallet_routes',
    __name__
)


 
# Deposit To Wallet API
 
@wallet_routes.route(
    '/wallet/deposit',
    methods=['POST']
)
def deposit_to_wallet():

    try:

      
        # Get JSON Data
        
        data = request.get_json()

       
        # Get Fields
       
        wallet_name = data.get(
            'wallet_name'
        )

        phone_number = data.get(
            'phone_number'
        )

        amount = data.get(
            'amount'
        )

       
        # Validation
       
        if (
            not wallet_name
            or not phone_number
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

       
        # Deposit Service
     
        success, message = (
            WalletService.deposit_to_wallet(
                wallet_name,
                phone_number,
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


 
# Withdraw From Wallet API
 
@wallet_routes.route(
    '/wallet/withdraw',
    methods=['POST']
)
def withdraw_from_wallet():

    try:

        
        # Get JSON Data
        
        data = request.get_json()

        
        # Get Fields
        
        wallet_name = data.get(
            'wallet_name'
        )

        phone_number = data.get(
            'phone_number'
        )

        amount = data.get(
            'amount'
        )
 
        # Validation
        
        if (
            not wallet_name
            or not phone_number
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

        
        # Withdraw Service
    
        success, message = (
            WalletService.withdraw_from_wallet(
                wallet_name,
                phone_number,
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