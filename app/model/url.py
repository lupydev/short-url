from sqlmodel import Field, SQLModel
import secrets


class URL(SQLModel, table=True):
    short_url: str = Field(
        primary_key=True,
        index=True,
        default_factory=lambda: "".join(
            secrets.choice(
                "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
            )
            for _ in range(8)
        ),
    )
    original_url: str


class URLRequest(SQLModel):
    original_url: str
