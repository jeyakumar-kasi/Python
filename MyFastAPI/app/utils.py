
import jwt
import uuid
import secrets
import datetime as dt
from collections.abc import Iterable

from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status

JWT_ALGORITHM = 'HS256'

# Password
# pip install passlib bcrypt
passwd_context = CryptContext(
    schemes=['bcrypt']
)

def generate_password_hash(password: str):
    return passwd_context.hash(password)

def verify_password(password: str, hash: str):
    return passwd_context.verify(password, hash)

# Access Token
# pip install PyJWT
def get_rand_str():
    return secrets.token_hex(16)
JWT_SECRET_KEY = get_rand_str()

def create_access_token(user_data: dict, expiry_time_s: int=3600, refresh=False): # secs
    payload = {}
    payload['user'] = user_data
    payload['exp'] = dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=expiry_time_s)
    payload['jti'] = str(uuid.uuid4())
    payload['refresh'] = refresh

    token = jwt.encode(
        payload,
        key=JWT_SECRET_KEY,
        algorithm=JWT_ALGORITHM
    )
    return token

def decode_token(token: str):
    return jwt.decode(
        token,
        key=JWT_SECRET_KEY,
        algorithms=[JWT_ALGORITHM]
    )


# RBAC
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
bearer_scheme = HTTPBearer(auto_error=False)

def validate_token(allowed_roles: Iterable[str]):
    required_roles = set(allowed_roles)

    def dependency(credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme)):
        if credentials is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Authorization Bearer token is required",
                headers={"WWW-Authenticate": "Bearer"},
            )

        try:
            token_data = decode_token(credentials.credentials)
        except jwt.PyJWTError as exc:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid or expired token",
                headers={"WWW-Authenticate": "Bearer"},
            ) from exc

        user_data = token_data.get("user")
        print(user_data)
        if not isinstance(user_data, dict) or user_data.get("role") not in required_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions",
            )
        return token_data
    
    return dependency
