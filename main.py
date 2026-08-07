from fastapi import Depends, FastAPI
from models import Product
from database import session, engine
from sqlalchemy.orm import Session
import database_models

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def greet():
    return "Hi from server"

products = [
    Product(id = 1,name = "Phone",description = "Budget Phone",price = 2500,quantity = 30),
    Product(id = 2,name = "Camera",description = "Budget Camera",price = 30000,quantity = 50),
    Product(id = 3,name = "Laptop",description = "Budget Laptop",price = 50000,quantity = 20),
    Product(id = 4,name = "Desktop",description = "Budget Desktop",price = 25000,quantity = 10)
]
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count
    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
init_db()

@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id:int,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
            return db_product
    return "product not found"

@app.post("/product")
def add_product(product: Product,db:Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    return product

@app.put("/product")
def update_product_by_id(id : int,product : Product,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db_product.name=product.name
        db_product.description=product.description
        db_product.price=product.price
        db_product.quantity=product.quantity
        db.commit()
        return "Product Updated"
    else:
        return "No product Found"

@app.delete("/product")
def delete_product_by_id(id : int,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return "Product Deleted"
    else:
        return "Product Id not found"
