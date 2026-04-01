from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix='/auth', tags=['Auth'])

users_db = [
    {"id": 1, "username": "admin", "email": "admin@test.com", "password": "hashed_123"},
    {"id": 2, "username": "user1", "email": "user1@test.com", "password": "hashed_456"},
]

class SignUpData(BaseModel):
    username: str
    email: str
    password: str

class LoginData(BaseModel):
    username: str
    password: str


@router.get('/')
async def sign_up_page():
    return {'message': 'signup sahifasi', 'fields': ['username', 'email', 'password']}


@router.get('/login')
async def login_page():
    return {'message': 'login sahifasi', 'fields': ['username', 'password']}


@router.post('/register')
async def register(data: SignUpData):
    exists = any(u['username'] == data.username for u in users_db)
    if exists:
        raise HTTPException(status_code=400, detail='Bu username band')
    new_user = {
        'id': len(users_db) + 1,
        'username': data.username,
        'email': data.email,
        'password': f'hashed_{data.password}',  # real loyihada bcrypt ishlatiladi
    }
    users_db.append(new_user)
    return {'message': "Ro'yxatdan o'tildi", 'user_id': new_user['id']}


@router.post('/login')
async def login(data: LoginData):
    user = next((u for u in users_db if u['username'] == data.username), None)
    if not user:
        raise HTTPException(status_code=404, detail='Foydalanuvchi topilmadi')
    # Real loyihada: bcrypt.verify(data.password, user['password'])
    if user['password'] != f'hashed_{data.password}':
        raise HTTPException(status_code=401, detail="Parol noto'g'ri")
    return {
        'message': 'Muvaffaqiyatli kirildi',
        'token': f'fake-jwt-token-{user["id"]}',  # real: JWT token
        'username': user['username'],
    }

@router.post('/{user_id}/delete')
async def user_delete(user_id: int):
    user = next((u for u in users_db if u['id'] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail='Foydalanuvchi topilmadi')
    users_db.remove(user)
    return {'message': f"{user['username']} o'chirildi"}
