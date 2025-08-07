from pydantic import BaseModel
class TicketBase(BaseModel):
    type: str
    price: float
    quantity: int

class TicketCreate(TicketBase):
    event_id: int

class TicketOut(TicketBase):
    id: int
    event_id: int

    class Config:
        orm_mode = True
