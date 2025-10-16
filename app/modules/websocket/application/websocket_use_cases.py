from app.shared.domain.services.websocket_service_contract import WebSocketServiceContract

class ConnectUseCase:
    def __init__(self, ws_service: WebSocketServiceContract):
        self._service = ws_service
        
    async def execute(self,websocket: any, client_id: str, room_name: str):
        await self._service.connect(websocket, client_id, room_name)
        
class DisconnectUseCase:
    def __init__(self, ws_service: WebSocketServiceContract):
        self._service = ws_service
        
    async def execute(self, client_id: str, room_name: str):
        self._service.disconnect(client_id, room_name)
        
class BroadcastUseCase:
    def __init__(self, ws_service: WebSocketServiceContract):
        self._service = ws_service
    
    async def execute(self, message: str, room_name: str):
        await self._service.broadcast(message, room_name)