from pydantic import BaseModel

class Ticket(BaseModel):
    message: str
