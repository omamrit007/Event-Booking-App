from datetime import datetime
from pydantic import BaseModel
from typing import Optional

class EventBase(BaseModel):
    title: str
    description: Optional[str] = None
    date: datetime
    venue: str

class EventCreate(EventBase):
    pass

class EventUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    date: Optional[datetime] = None
    venue: Optional[str] = None

class EventOut(EventBase):
    id: int
    organizer_id: int

    class Config:
        orm_mode = True
