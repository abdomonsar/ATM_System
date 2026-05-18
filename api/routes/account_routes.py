from flask import (
    Blueprint,
    request,
    jsonify
)

from services.account_service import (
    AccountService
)

account_routes = Blueprint(
    'account_routes',
    __name__
)


# ====================================
# Create Account API
# ====================================
@account_routes.route(
    '/account/create',
    methods=['POST']
)
def create_account():

    try:

       
        # Get JSON Data
        
        data = request.get_json()
        print(data)
        
        # Get Fields
       
        full_name = data.get(
            'full_name'
        )

        phone = data.get(
            'phone'
        )

        pin = data.get(
            'pin'
        )

        account_number = data.get(
            'account_number'
        )

        account_type = data.get(
            'account_type'
        )

        
        # Validation
        
        if (
            not full_name
            or not phone
            or not pin
            or not account_number
            or not account_type
        ):

            return jsonify({

                "success": False,

                "message":
                "All fields are required."

            }), 400

       
        # Validate Phone
         
        if not phone.isdigit() or len(phone) != 9:
            
            return jsonify({ 
                            
                "success": False, 
                
                "message": "Phone number must contain digits only and be exactly 9 digits long." 
            }), 400


      
        # Validate PIN
        
        if len(pin) != 4:

            return jsonify({

                "success": False,

                "message":
                "PIN must contain 4 digits."

            }), 400
        

        # Create Account
      
        success, message = (
            AccountService.create_account(
                full_name,
                phone,
                pin,
                account_number,
                account_type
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

        }), 201

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500