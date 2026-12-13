from fastapi import FastAPI, Form, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Product(BaseModel):
    name: str
    price: int
    stock: int

products = [
    {"id": 1, "name": "키보드", "price": 35000, "stock": 10},
    {"id": 2, "name": "마우스", "price": 20000, "stock": 15},
    {"id": 3, "name": "모니터", "price": 250000, "stock": 5},
    {"id": 4, "name": "책상", "price": 150000, "stock": 3},
    {"id": 5, "name": "의자", "price": 80000, "stock": 8},
]


@app.get("/products")
def product(size:int):
    if size >= len(products):
        return {
            "count: ":len(products),
            "products: ":products,
        }
    elif size <= 0:
        raise HTTPException(status_code=400,detail="잘못된 입력값.")
    else:
        return {
            "count: ": size,
            "products: ": products[:size],
        }
@app.get("/products/{product_id}")
def product_id(product_id:int):
    for x in products:
        if product_id == x["id"]:
            return x
    raise HTTPException(status_code=404,detail="상품을 찾을 수 없습니다.")

@app.post("/products", status_code=201)
def product_insert(x:Product):
    if x.name == "" or x.name.strip() =="" or x.price <= 0 or x.stock <0:
        raise HTTPException(status_code=400,detail="잘못된 입력값.")
    for i in products:
        if x.name == i["name"]:
            raise HTTPException(status_code=409,detail="데이터 중복")
    new_product={
            "id": len(products)+1 ,
            "name": x.name,
            "price": x.price,
            "stock": x.stock
        }
    products.append(new_product)
    return new_product

@app.post("/orders")
def orders(
    product_id:int= Form(),
    quantity:int= Form(),
    customer:str= Form()
):

    if product_id < 1 or product_id > len(products):
        raise HTTPException(status_code=404, detail="상품이 없습니다.")
    order = products[product_id - 1]
    if customer.strip() == "":
        raise HTTPException(status_code=400, detail="상품이 없습니다.")
    if quantity <= 0:
        raise HTTPException(status_code=400, detail="주문 수량은 1개 이상이어야 합니다.")
    if quantity > order["stock"]:
        raise HTTPException(status_code=400, detail="재고가 부족합니다.")

    order["stock"] -= quantity

    order_product = {
            "message": "주문이 완료되었습니다.",
            "customer": customer,
            "product_id": product_id,
            "product_name": order["name"],
            "quantity": quantity,
            "total_price": order["price"]*quantity,
            "remaining_stock": order["stock"]
        }
    return order_product