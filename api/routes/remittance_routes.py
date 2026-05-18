from flask import (
    Blueprint,
    request,
    jsonify
)

from services.remittance_service import (
    RemittanceService
)

remittance_routes = Blueprint(
    'remittance_routes',
    __name__
)


 
# Send Remittance API
 
@remittance_routes.route(
    '/send-remittance',
    methods=['POST']
)
def send_remittance():

    try:

        
        # Get JSON Data
      
        data = request.get_json()
 
        # Get Fields
       
        sender_name = data.get(
            'sender_name'
        )

        receiver_name = data.get(
            'receiver_name'
        )

        phone_number = data.get(
            'phone_number'
        )

        network_name = data.get(
            'network_name'
        )

        amount = data.get(
            'amount'
        )

       
        # Validation
       
        if (
            not sender_name
            or not receiver_name
            or not phone_number
            or not network_name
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

        
        # Send Remittance
        
        success, message, transfer_number = (
            RemittanceService.send_remittance(
                sender_name,
                receiver_name,
                phone_number,
                network_name,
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

            "message": message,

            "transfer_number":
            transfer_number

        }), 200

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500


 
# Collect Remittance API
 
@remittance_routes.route(
    '/collect-remittance',
    methods=['POST']
)
def collect_remittance():

    try:

       
        # Get JSON Data
       
        data = request.get_json()

       
        # Get Fields
       
        transfer_number = data.get(
            'transfer_number'
        )

        receiver_name = data.get(
            'receiver_name'
        )

        phone_number = data.get(
            'phone_number'
        )

        amount = data.get(
            'amount'
        )

        
        # Validation
      
        if (
            not transfer_number
            or not receiver_name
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

       
        # Collect Remittance
      
        success, message, remittance = (
            RemittanceService.collect_remittance(
                transfer_number,
                receiver_name,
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

            "message": message,

            "remittance":
            remittance

        }), 200

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500