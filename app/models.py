from sqlmodel import SQLModel, Field
from datetime import datetime
from sqlalchemy.orm import relationship


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str


class Organization(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str


class OrganizationUser(SQLModel, table=True):
    user_id: int = Field(foreign_key="user.id", primary_key=True)
    organization_id: int = Field(
        foreign_key="organization.id", primary_key=True
    )

    role: str
    joined_at: datetime = Field(default_factory=datetime.utcnow)


# 👉 SQLAlchemy relationships (KEY PART)
User.organization_links = relationship(
    "OrganizationUser", back_populates="user", lazy="selectin"
)

Organization.user_links = relationship(
    "OrganizationUser", back_populates="organization", lazy="selectin"
)

OrganizationUser.user = relationship(
    "User", back_populates="organization_links"
)

OrganizationUser.organization = relationship(
    "Organization", back_populates="user_links"
)
