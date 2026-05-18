from flask import (
    Blueprint,
    jsonify
)

from services.profile_service import (
    ProfileService
)

profile_routes = Blueprint(
    'profile_routes',
    __name__
)



# Get Profile API

@profile_routes.route(
    '/profile/<account_number>',
    methods=['GET']
)
def get_profile(
    account_number
):

    try:

        # =========================
        # Validation
        # =========================
        if not account_number:

            return jsonify({

                "success": False,

                "message":
                "Account number is required."

            }), 400

       
        # Get Profile
       
        profile = (
            ProfileService.get_profile(
                account_number
            )
        )

       
        # Profile Not Found
       
        if not profile:

            return jsonify({

                "success": False,

                "message":
                "Profile not found."

            }), 404

      
        # Success
      
        return jsonify({

            "success": True,

            "message":
            "Profile retrieved successfully.",

            "profile":
            profile

        }), 200

    except Exception as error:

        return jsonify({

            "success": False,

            "message": str(error)

        }), 500