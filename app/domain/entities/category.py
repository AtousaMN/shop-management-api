from dataclasses import dataclass
from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.exceptions.category import InvalidCategoryName


@dataclass
class Category:
    id: UUID
    name: str
    description: str | None
    is_active: bool
    created_at: datetime

    def __post_init__(self) -> None:
        self.name = self._validate_name(self.name)

    @classmethod
    def create(
        cls,
        name: str,
        description: str | None = None,
    ) -> "Category":
        return cls(
            id=uuid4(),
            name=name,
            description=description,
            is_active=True,
            created_at=datetime.now(timezone.utc),
        )

    def rename(self, name: str) -> None:
        self.name = self._validate_name(name)

    def change_description(
        self, description: str | None
    ) -> None:
        self.description = description

    def deactivate(self) -> None:
        self.is_active = False

    def activate(self) -> None:
        self.is_active = True

    @staticmethod
    def _validate_name(name: str) -> str:
        name = name.strip()

        if not 2 <= len(name) <= 100:
            raise InvalidCategoryName(
                "Category name must be between 2 and 100 characters."
            )

        return name
