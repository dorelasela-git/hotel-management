"""
MiaMar Hotel - home page API 

Registered in app.py with:
    from homepage_bac import homepage_bp
    app.register_blueprint(homepage_bp)
"""
from flask import Blueprint, jsonify

homepage_bp = Blueprint("homepage", __name__)

# Sample data taken from the home page design
ROOMS = [
    {
        "id": 1,
        "name": "Standard Double",
        "max_guests": 2,
        "price_per_night": 120.00,
        "currency": "EUR",
        "image": "standard-double.jpg",
    },
    {
        "id": 2,
        "name": "Superior Twin",
        "max_guests": 2,
        "price_per_night": 160.00,
        "currency": "EUR",
        "image": "superior-twin.jpg",
    },
    {
        "id": 3,
        "name": "Family Suite",
        "max_guests": 4,
        "price_per_night": 240.00,
        "currency": "EUR",
        "image": "family-suite.jpg",
    },
]


@homepage_bp.route("/api/home", methods=["GET"])
def get_home():
    """Everything the home page shows, in one call."""
    return jsonify(
        {
            "hotel_name": "MiaMar Hotel",
            "navigation": [
                {"label": "Home", "path": "/"},
                {"label": "My reservations", "path": "/reservations"},
                {"label": "Profile", "path": "/profile"},
            ],
            "hero": {
                "title": "Welcome to MiaMar Hotel",
                "subtitle": "Relax, unwind and enjoy a comfortable stay.",
                "button_label": "Find a room",
                "button_path": "/rooms",
            },
            "about": {
                "title": "About us",
                "paragraphs": [
                    "Placeholder: a short introduction to MiaMar Hotel, its history and what makes it a good place to stay.",
                    "Placeholder: a second paragraph about the hotel's service or location.",
                ],
            },
            "rooms_title": "Our rooms",
            "rooms": ROOMS,
            "footer": "MiaMar Hotel · Address and contact details to be added",
        }
    ), 200


@homepage_bp.route("/api/home/rooms", methods=["GET"])
def get_home_rooms():
    """Only the 'Our rooms' cards."""
    return jsonify(ROOMS), 200