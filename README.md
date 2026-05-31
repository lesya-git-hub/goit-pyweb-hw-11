# Contact Management REST API

A REST API for managing contacts built with FastAPI, SQLAlchemy, PostgreSQL, and Pydantic.

## Features

* Create a new contact
* Retrieve all contacts
* Retrieve a contact by ID
* Update an existing contact
* Delete a contact
* Search contacts by first name, last name, or email
* Retrieve contacts with birthdays in the next 7 days
* Automatic API documentation with Swagger UI

## Technologies Used

* Python 3
* FastAPI
* SQLAlchemy
* PostgreSQL
* Pydantic
* Uvicorn

## Project Structure

```text
.
├── crud.py
├── database.py
├── main.py
├── models.py
├── schemas.py
├── requirements.txt
├── README.md
└── .env
```

## Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/goit-pyweb-hw-11.git
cd goit-pyweb-hw-11
```

### Create and activate virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

## Database Configuration

Create a `.env` file in the project root directory:

```env
DATABASE_URL=postgresql+psycopg2://postgres:password@localhost:5432/postgres
```

## Run the Application

```bash
uvicorn main:app --reload
```

Application will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc documentation:

```text
http://127.0.0.1:8000/redoc
```

## API Endpoints

| Method | Endpoint                      | Description        |
| ------ | ----------------------------- | ------------------ |
| POST   | /contacts/                    | Create contact     |
| GET    | /contacts/                    | Get all contacts   |
| GET    | /contacts/{contact_id}        | Get contact by ID  |
| PUT    | /contacts/{contact_id}        | Update contact     |
| DELETE | /contacts/{contact_id}        | Delete contact     |
| GET    | /contacts/birthdays/next-week | Upcoming birthdays |

## Search Contacts

Search by:

* First name
* Last name
* Email

Example:

```text
GET /contacts/?first_name=Lesya
GET /contacts/?last_name=Sakhnovska
GET /contacts/?email=lesya@example.com
```

## Author

Lesya Sakhnovska

GoIT Python Web Development Course
