# SQLModel Many-to-Many with Extra Fields (Demo)

This demo shows how to correctly handle a many-to-many relationship
with extra fields using SQLModel + SQLAlchemy.

## Scenario
- A user can join multiple organizations
- An organization can have multiple users
- The relationship stores extra data like role and joined date

## How to Run

```bash
pip install -r requirements.txt
python app/main.py
