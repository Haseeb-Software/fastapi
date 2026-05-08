from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import product
from Database import Sessionlocal ,engine
import Database_model
from sqlalchemy.orm import Session
app = FastAPI()
app.add_middleware(
    CORSMiddleware
    ,allow_origins=["http://localhost:3000"]
    ,allow_methods=["*"]
    )

Database_model.base.metadata.create_all(bind=engine)
@app.get("/")
def greet():
    return "Welcome to My World"
Products = [
    product(id=1, name="phone", description="A smartphone", price=999.99, quantity=10),
    product(id=2, name="laptop", description="A powerful laptop", price=1999.99, quantity=  5),
    product(id=5, name="headphones", description="Noise-cancelling headphones", price=199.99, quantity=20),
    product(id=6, name="smartwatch", description="A stylish smartwatch", price=299.99, quantity=15)
]
def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()
def init_db():
    db = Sessionlocal()
    count = db.query(Database_model.product).count()
    if count == 0:
        for product in Products:
            db.add(Database_model.product(**product.model_dump()))
    db.commit()
init_db()
@app.get("/products/")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(Database_model.product).all()
    return db_products
@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = db.query(Database_model.product).filter(Database_model.product.id == id).first()
    if db_product:
        return db_product
    return "Product not found"
@app.post("/products/")
def create_product(product: product, db: Session = Depends(get_db)):
    db.add(Database_model.product(**product.model_dump()))
    db.commit()
    return product
@app.put("/products/{id}")
def update_product(id: int, product: product, db: Session = Depends(get_db)):
    db_product = db.query(Database_model.product).filter(Database_model.product.id == id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return "Product Updated Successfully"
    else:
        return "Product not found"
@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = db.query(Database_model.product).filter(Database_model.product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
    else:
        "Product not found"
