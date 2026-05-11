from fastapi import FastAPI
from app.database import Base, engine
from app.controllers import item_controller

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Register routes
app.include_router(item_controller.router)
