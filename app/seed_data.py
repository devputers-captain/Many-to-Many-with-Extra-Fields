from datetime import datetime
from sqlmodel import Session
from database import engine
from models import User, Organization, OrganizationUser


def seed():
    with Session(engine) as session:
        # Users
        alice = User(name="Alice")
        bob = User(name="Bob")

        # Organizations
        acme = Organization(name="Acme Corp")
        beta = Organization(name="Beta Inc")

        session.add_all([alice, bob, acme, beta])
        session.commit()

        # Relationships with extra fields
        session.add_all(
            [
                OrganizationUser(
                    user_id=alice.id, organization_id=acme.id, role="Admin"
                ),
                OrganizationUser(
                    user_id=bob.id, organization_id=acme.id, role="Member"
                ),
                OrganizationUser(
                    user_id=alice.id, organization_id=beta.id, role="Manager"
                ),
            ]
        )

        session.commit()
        print("✅ Demo data inserted")
