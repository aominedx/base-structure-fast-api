from sqlalchemy.orm import Mapped, MappedColumn


class IntIdPkMixin:

    id: Mapped[int] = MappedColumn(primary_key=True)
