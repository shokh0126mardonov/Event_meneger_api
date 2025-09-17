from fastapi import FastAPI
from .database import Base, engine
from .models import users
from .routers.users import router as user_router
from .routers.events import router as event_router
# from .routers.venues import router as venue_router
# from .routers.tickets import router as ticket_router
# from .routers.orders import router as order_router

app = FastAPI(title="Event Manager API")

Base.metadata.create_all(engine)

app.include_router(user_router)
app.include_router(event_router)
# app.include_router(venue_router)        
# app.include_router(ticket_router)
# app.include_router(order_router)