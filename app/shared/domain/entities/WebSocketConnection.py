from dataclasses import dataclass

@dataclass
class WebSocketConnection:

    room_name: str
    client_id: str 