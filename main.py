from fastapi import FastAPI, Request
from products.urls import router as products_router
from users.urls import router as user_router

app = FastAPI(title="Mavjud loyiha")

app.include_router(router=products_router)
app.include_router(router=user_router)


@app.get('/')
async def index():
    return {'message': 'Home page'}


@app.get('/test/')
async def test():
    return {'message': 'test'}


@app.post('/data')
async def data_get(request: Request):
    data = await request.json()
    return {'ism': data.get('name'), 'yosh': data.get('age')}
