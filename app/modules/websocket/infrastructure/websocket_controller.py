import uuid
from fastapi import APIRouter, Depends, WebSocket, WebSocketDisconnect
from app.modules.websocket.application.websocket_use_cases import ConnectUseCase, DisconnectUseCase, BroadcastUseCase
from app.modules.websocket.infrastructure.websocket_service_impl import WebsocketServiceImpl
from app.modules.websocket.infrastructure.websocket_requests import MessageRequest
router = APIRouter(tags=["WebSocket"])

websocket_service = WebsocketServiceImpl()
connect_use_case = ConnectUseCase(websocket_service)
disconnect_use_case = DisconnectUseCase(websocket_service)
broadcast_use_case = BroadcastUseCase(websocket_service)

@router.websocket("/ws/{room_name}")
async def websocket_endpoint(websocket: WebSocket, room_name: str):
    client_id = str(uuid.uuid4())
    
    await connect_use_case.execute(websocket, client_id, room_name)
    await broadcast_use_case.execute(f"cliente conectado: {client_id}", room_name)
    try:
        while True:
            data = await websocket.receive_text()
            await broadcast_use_case.execute(data, room_name)
    except WebSocketDisconnect:
        await broadcast_use_case.execute(f"cliente desconectado: {client_id}", room_name)
        await disconnect_use_case.execute(client_id, room_name)


@router.post("/send-to-room/{room_name}")
async def send_to_room(room_name: str, request_body: MessageRequest):
    await broadcast_use_case.execute(request_body.message, room_name)
    return {"message": f"room: {room_name} mensaje:{request_body.message}"}
        

    
