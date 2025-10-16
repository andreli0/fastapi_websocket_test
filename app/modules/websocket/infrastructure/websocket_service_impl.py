from fastapi import WebSocket, logger
from typing import Dict
from app.shared.domain.services.websocket_service_contract import WebSocketServiceContract

class WebsocketServiceImpl(WebSocketServiceContract):
    def __init__(self):
        self._connections: Dict[str, Dict[str, WebSocket]] = {}
        print("✅ ConnectionManager inicializado.")
    async def connect(self, websocket: WebSocket, client_id: str, room_name: str):
        await websocket.accept()
        if room_name not in self._connections:
            self._connections[room_name] = {}
        self._connections[room_name][client_id] = websocket
        print(f"🔌 Cliente {client_id} conectado a la sala '{room_name}'.")
        print(f"Estado actual de las salas: {list(self._connections.keys())}")
    
    def disconnect(self, client_id: str, room_name: str):
        if room_name in self._connections and client_id in self._connections[room_name]:
            del self._connections[room_name][client_id]
            if not self._connections[room_name]:
                del self._connections[room_name]
        print(f"🔌 Cliente {client_id} desconectado de la sala '{room_name}'.")
        print(f"Estado actual de las salas: {list(self._connections.keys())}")

    async def broadcast(self, message: str, room_name: str):
        print(f"📡 Intentando enviar broadcast a la sala '{room_name}'.")
        print(f"Salas disponibles en este worker: {list(self._connections.keys())}")
        if room_name in self._connections:
            print(f"✅ Sala '{room_name}' encontrada. Enviando a {len(self._connections[room_name])} cliente(s).")
            for connection in self._connections[room_name].values():
                await connection.send_text(data=message)
                print(f"mensaje: {message}, enviado")
        else:
            print(f"❌ ERROR: La sala '{room_name}' no fue encontrada en este worker.")