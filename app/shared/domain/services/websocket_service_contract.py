from abc import ABC, abstractmethod
from typing import Any

class WebSocketServiceContract(ABC):
    @abstractmethod 
    async def connect(self, websocket: Any, client_id: str, room_name: str):
        pass
    
    @abstractmethod
    def disconnect(self, client_id: str, room_name: str):
        pass
    
    @abstractmethod
    async def broadcast(self, message: str, room_name: str):
        pass