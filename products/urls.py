from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix='/products', tags=['Products'])

# In-memory "database"
products_db = [
    {"id": 1, "name": "Olma", "price": 5000, "stock": 100},
    {"id": 2, "name": "Anor", "price": 12000, "stock": 50},
    {"id": 3, "name": "Gilos", "price": 20000, "stock": 30},
]

class ProductCreate(BaseModel):
    name: str
    price: float
    stock: int = 0

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None



@router.get('/')
async def products_list():
    return {'products': products_db, 'total': len(products_db)}


@router.get('/{product_id}')
async def product_detail(product_id: int):
    product = next((p for p in products_db if p['id'] == product_id), None)
    if not product:
        raise HTTPException(status_code=404, detail='Mahsulot topilmadi')
    return product


@router.post('/add')
async def product_add(product: ProductCreate):
    new_product = {'id': len(products_db) + 1, **product.dict()}
    products_db.append(new_product)
    return {'message': "Mahsulot qo'shildi", 'product': new_product}


@router.post('/{product_id}/update')
async def product_update(product_id: int, data: ProductUpdate):
    product = next((p for p in products_db if p['id'] == product_id), None)
    if not product:
        raise HTTPException(status_code=404, detail='Mahsulot topilmadi')
    update_data = {k: v for k, v in data.dict().items() if v is not None}
    product.update(update_data)
    return {'message': 'Mahsulot yangilandi', 'product': product}


@router.post('/{product_id}/delete')
async def product_delete(product_id: int):
    product = next((p for p in products_db if p['id'] == product_id), None)
    if not product:
        raise HTTPException(status_code=404, detail='Mahsulot topilmadi')
    products_db.remove(product)
    return {'message': f"{product['name']} o'chirildi"}
