from datetime import date, timedelta

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas
from database import engine, Base, get_db
from models import Contact

app = FastAPI()

Base.metadata.create_all(engine)


@app.get("/")
def root():
    return {"message": "Contacts API"}


@app.post("/contacts/", response_model=schemas.ContactResponse)
def create_contact(
    contact: schemas.ContactCreate,
    db: Session = Depends(get_db)
):
    return crud.create_contact(db, contact)


@app.get("/contacts/", response_model=list[schemas.ContactResponse])
def get_contacts_route(
    skip: int = 0,
    limit: int = 100,
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
    db: Session = Depends(get_db),
):
    return crud.get_contacts(
        db=db,
        skip=skip,
        limit=limit,
        first_name=first_name,
        last_name=last_name,
        email=email,
    )


@app.get("/contacts/birthdays/next-week", response_model=list[schemas.ContactResponse])
def upcoming_birthdays(db: Session = Depends(get_db)):
    today = date.today()
    next_week = today + timedelta(days=7)

    contacts = db.query(Contact).all()
    upcoming = []

    for contact in contacts:
        birthday_this_year = contact.birthday.replace(year=today.year)

        if today <= birthday_this_year <= next_week:
            upcoming.append(contact)

    return upcoming


@app.get("/contacts/{contact_id}", response_model=schemas.ContactResponse)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = crud.get_contact(db, contact_id)

    if contact is None:
        raise HTTPException(status_code=404, detail="Contact not found")

    return contact


@app.put("/contacts/{contact_id}", response_model=schemas.ContactResponse)
def update_contact(
    contact_id: int,
    contact_data: schemas.ContactUpdate,
    db: Session = Depends(get_db)
):
    contact = crud.update_contact(db, contact_id, contact_data)

    if contact is None:
        raise HTTPException(status_code=404, detail="Contact not found")

    return contact


@app.delete("/contacts/{contact_id}", response_model=schemas.ContactResponse)
def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = crud.delete_contact(db, contact_id)

    if contact is None:
        raise HTTPException(status_code=404, detail="Contact not found")

    return contact