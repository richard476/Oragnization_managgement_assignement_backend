# backend\app\utils\auth.py
from typing import Any, Dict
import jwt
from datetime import datetime, timedelta
from pydantic import BaseModel
from app.utils.config import settings  # uses your Settings from config.py

class AuthHandler:
    """
    Simple JWT helper expected by the routes.
    Routes call: AuthHandler.encode_token(payload) and AuthHandler.verify_token(token)
    """

    @staticmethod
    def _get_secret() -> str:
        # keep using settings.JWT_SECRET from your config
        return getattr(settings, "JWT_SECRET", "SUPER_SECRET_KEY")

    @staticmethod
    def _get_algo() -> str:
        return getattr(settings, "JWT_ALGORITHM", "HS256")

    @staticmethod
    def _get_exp_minutes() -> int:
        return int(getattr(settings, "ACCESS_TOKEN_EXPIRE_MINUTES", 60))

    @classmethod
    def encode_token(cls, payload: Dict[str, Any]) -> str:
        """
        Create a JWT token. `payload` should be a serializable dict with the claims
        your routes expect (e.g. {"org_name": "...", "email": "..."}).
        """
        now = datetime.utcnow()
        exp = now + timedelta(minutes=cls._get_exp_minutes())
        to_encode = payload.copy()
        to_encode.update({"exp": exp, "iat": now})
        secret = cls._get_secret()
        algo = cls._get_algo()
        # jwt.encode returns a str in PyJWT >= 2.x
        token = jwt.encode(to_encode, secret, algorithm=algo)
        return token

    @classmethod
    def verify_token(cls, token: str) -> Dict[str, Any]:
        """
        Verify and decode a token. Raises jwt exceptions on failure.
        Returns the payload dict on success.
        """
        secret = cls._get_secret()
        algo = cls._get_algo()
        payload = jwt.decode(token, secret, algorithms=[algo])
        return payload
