from datetime import date
from typing import Optional

from pydantic import BaseModel, EmailStr


class ContactCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    phone: str
    birthday: date
    additional_data: Optional[str] = None


class ContactResponse(ContactCreate):
    id: int

    class Config:
        from_attributes = True

class ContactUpdate(ContactCreate):
    pass

