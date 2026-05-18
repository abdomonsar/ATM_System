from flask import (
    Blueprint,
    request,
    jsonify
)

from services.change_pin_service import (
    ChangePinService
)

change_pin_routes = Blueprint(
    'change_pin_routes',
    __name__
)



# Change PIN API

@change_pin_routes.route(
    '/change-pin',
    methods=['POST']
)
def change_pin():

    try:

        # Get JSON Data
       
        data = request.get_json()

     
        # Get Fields
      
        account_number = data.get(
            'account_number'
        )

        current_pin = data.get(
            'current_pin'
        )

        new_pin = data.get(
            'new_pin'
        )

       
        # Validation
       
        if (
            not account_number
            or not current_pin
            or not new_pin
        ):

            return jsonify({

                "success": False,

                "message":
                "All fields are required."

            }), 400

       
        # Validate New PIN Length
     
        if len(str(new_pin)) != 4:

            return jsonify({

                "success": False,

                "message":
                "New PIN must contain 4 digits."

            }), 400

       
        # Change PIN
      
        success, message = (
            ChangePinService.change_pin(
                account_number,
                current_pin,
                new_pin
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