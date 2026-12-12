

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import JSONResponse

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models import User
from app.db import get_session
from app.utils import generate_password_hash, verify_password, create_access_token, validate_token

auth_router = APIRouter(prefix='/api/v1/auth', tags=['auth'])
user_router = APIRouter(prefix='/api/v1/users', tags=['users'])
book_router = APIRouter(prefix='/api/v1/books', tags=['books'])


@auth_router.post('/login')
async def login(requst: Request, session: AsyncSession=Depends(get_session)):
    payload = {
        'username': 'jey',
        'email': 'jey@gmail.com',
        'password': 'hello'
    }

    user = await session.scalar(select(User).where(User.email == payload['email']))
    if user is None or not verify_password(payload['password'], user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Invalid credentials")

    # Generate Token
    token_user_data = {'user_id': user.user_id, 'role': 'ADMIN'}
    access_token = create_access_token(user_data=token_user_data)

    refresh_token = create_access_token(
        user_data=token_user_data,
        refresh=True,
        expiry_time_s=3600 * 24  # 1 day
    )
    return JSONResponse(
        content={
            'message': 'Login Successful',
            'access_token': access_token,
            'refresh_token': refresh_token,
            'user': {
                'user_id': user.user_id,
                'username': user.username,
                'role': token_user_data['role']
            }
        }
    )



@book_router.get('/')
async def get_books(request: Request, session: AsyncSession=Depends(get_session), user_details=Depends(validate_token(['ADMIN', 'USER']))):
    return JSONResponse(user_details)


@user_router.get('/')
async def get_users(request: Request, session: AsyncSession = Depends(get_session), user_details=Depends(validate_token(['ADMIN']))):
    result = await session.scalars(select(User))
    return [user.username for user in result.all()]

    # Without "Depends" (DO NOT REMOVE)
    # async with session_factory() as session:
    #     result = await session.scalars(select(User))
    #     return [user.username for user in result.all()]

    # By using "get_session()" method (DO NOT REMOVE)
    # async for session in get_session():
    #     result = await session.scalars(select(User))
    #     return [user.username for user in result.all()]


@user_router.post('/')
async def create_user(session: AsyncSession = Depends(get_session)):
    data = {
        'username': 'Jey',
        'email': 'jey@gmail.com',
        'password': generate_password_hash('hello'),
    }
    new_user = User(**data)

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)
    return {
        'user_id': new_user.user_id,
        'username': new_user.username,
        'email': new_user.email,
    }