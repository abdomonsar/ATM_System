from flask import (
    Blueprint,
    request,
    jsonify
)

from services.reset_pin_service import (
    ResetPinService
)

reset_pin_routes = Blueprint(
    'reset_pin_routes',
    __name__
)


 
# Search Account API
 
@reset_pin_routes.route(
    '/reset-pin/search',
    methods=['POST']
)
def search_account():

    try:

       
        # Get JSON Data
    
        data = request.get_json()

      
        # Get Fields
        
        account_number = data.get(
            'account_number'
        )

        phone_number = data.get(
            'phone_number'
        )

       
        # Validation
     
        if (
            not account_number
            or not phone_number
        ):

            return jsonify({

                "success": False,

                "message":
                "All fields are required."

            }), 400

       
        # Search Account
       
        account = (
            ResetPinService.search_account(
                account_number,
                phone_number
            )
        )

       
        # Account Not Found
    
        if not account:

            return jsonify({

                "success": False,

                "message":
                "Account not found."

            }), 404

         # Success
       
        return jsonify({

            "success": True,

            "message":
            "Account found.",

            "account":
            account

        }), 200

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500


# Reset PIN API

@reset_pin_routes.route(
    '/reset-pin',
    methods=['POST']
)
def reset_pin():

    try:

      
        # Get JSON Data
       
        data = request.get_json()

       
        # Get Fields
    
        account_number = data.get(
            'account_number'
        )

        phone_number = data.get(
            'phone_number'
        )

    
        # Validation
      
        if (
            not account_number
            or not phone_number
        ):

            return jsonify({

                "success": False,

                "message":
                "All fields are required."

            }), 400

       
        # Reset PIN
     
        success, message = (
            ResetPinService.reset_pin(
                account_number,
                phone_number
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