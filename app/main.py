from database import create_db_and_tables, get_session
from models import User
from seed_data import seed


def main():
    create_db_and_tables()
    seed()

    with get_session() as session:
        user = session.get(User, 1)  # Alice

        print(f"\nUser: {user.name}")
        for link in user.organization_links:
            print(
                f"Organization: {link.organization.name}, "
                f"Role: {link.role}, "
                f"Joined At: {link.joined_at}"
            )


if __name__ == "__main__":
    main()
