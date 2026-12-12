
from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware


from app.db import init_db
from app.router import book_router, user_router, auth_router

@asynccontextmanager
async def life_span(app: FastAPI):
    print('Server is starting...')
    await init_db()
    yield
    print('Stopping the Server...')


app = FastAPI(
    lifespan=life_span,

    title="My App",
    description="This is my app",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(book_router) #, prefix='/api/v1/books', tags=['books'])
app.include_router(user_router)
app.include_router(auth_router)
