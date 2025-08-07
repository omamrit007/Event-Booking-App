from pydantic import BaseModel
from datetime import datetime
class BookingBase(BaseModel):
    quantity: int

class BookingCreate(BookingBase):
    event_id: int
    ticket_id: int

class BookingOut(BookingBase):
    id: int
    customer_id: int
    event_id: int
    ticket_id: int
    booked_at: datetime

    class Config:
        orm_mode = True
