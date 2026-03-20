from flask import Flask
from .like_routes import initialize_routes
from .token_manager import TokenCache

def create_app():
    app = Flask(__name__)

    # ✅ Multi gateway servers (fallback enabled)
    SERVERS = {
        "PK": [
            "https://clientbp.ggpolarbear.com",
            "https://clientbp.ggblueshark.com",
            "https://clientbp.ggshark.com"
            "https://clientbp.ggwhitehawk.com"

        ],
        "IND": [
            "https://clientbp.ggblueshark.com"
        ],
        "SG": [
            "https://clientbp.ggpolarbear.com"
        ]
    }

    token_cache = TokenCache()
    token_cache.start_background_refresh()

    initialize_routes(app, SERVERS, token_cache)

    return app


app = create_app()