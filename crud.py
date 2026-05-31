from sqlalchemy.orm import Session

import models
import schemas


def create_contact(db: Session, contact: schemas.ContactCreate):
    db_contact = models.Contact(**contact.model_dump())
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact


def get_contacts(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
):
    query = db.query(models.Contact)

    if first_name:
        query = query.filter(models.Contact.first_name.ilike(f"%{first_name}%"))

    if last_name:
        query = query.filter(models.Contact.last_name.ilike(f"%{last_name}%"))

    if email:
        query = query.filter(models.Contact.email.ilike(f"%{email}%"))

    return query.offset(skip).limit(limit).all()


def get_contact(db: Session, contact_id: int):
    return db.query(models.Contact).filter(models.Contact.id == contact_id).first()


def update_contact(
    db: Session,
    contact_id: int,
    contact_data: schemas.ContactUpdate
):
    contact = get_contact(db, contact_id)

    if contact:
        for key, value in contact_data.model_dump().items():
            setattr(contact, key, value)

        db.commit()
        db.refresh(contact)

    return contact


def delete_contact(db: Session, contact_id: int):
    contact = get_contact(db, contact_id)

    if contact:
        db.delete(contact)
        db.commit()

    return contact