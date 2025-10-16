from fastapi import FastAPI
from app.modules.websocket.infrastructure.websocket_controller import router

app = FastAPI(title="Websocket Test API")

app.include_router(router=router)

