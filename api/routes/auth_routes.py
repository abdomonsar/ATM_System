from flask import (
    Blueprint,
    request,
    jsonify
)

from services.auth_service import (
    AuthService
)

auth_routes = Blueprint(
    'auth_routes',
    __name__
)


# ====================================
# Login API
# ====================================
@auth_routes.route(
    '/login',
    methods=['POST']
)
def login():

    try:

       
        # Get JSON Data
      
        data = request.get_json()

      
        # Get Fields
      
        account_number = data.get(
            'account_number'
        )

        pin = data.get(
            'pin'
        )

      
        # Validate Empty Fields
       
        if not account_number or not pin:

            return jsonify({

                "success": False,

                "message":
                "All fields are required."

            }), 400

      
        # Validate Login
       
        result = (
            AuthService.validate_pin(
                account_number,
                pin
            )
        )

      
        # Login Success
       
        if result == "success":

            return jsonify({

                "success": True,

                "message":
                "Login successful.",

                "account_number":
                account_number

            }), 200

        # Account Locked
       
        if result == "locked":

            return jsonify({

                "success": False,

                "message":
                "Account is locked.\n\n"
                "Please contact support:\n"
                "1189"

            }), 403

        # Invalid Login
      
        if isinstance(result, dict):

            remaining = result[
                "remaining"
            ]

            return jsonify({

                "success": False,

                "message":
                "Invalid account number or PIN.",

                "remaining_attempts":
                remaining

            }), 401

       
        # Account Not Found
        
        if result == "not_found":

            return jsonify({

                "success": False,

                "message":
                "Account does not exist."

            }), 404

       
        # Database Error
       
        if result == "db_error":

            return jsonify({

                "success": False,

                "message":
                "Database connection failed."

            }), 500

       
        # Unknown Error
      
        return jsonify({

            "success": False,

            "message":
            "Something went wrong."

        }), 500

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500