import math
from typing import ClassVar, TypeVar

from fastapi import HTTPException, status
from pydantic import BaseModel, Field, computed_field
from sqlmodel import SQLModel, select
from sqlmodel.sql.expression import SelectOfScalar

T = TypeVar("T", bound=BaseModel)
TModel = TypeVar("TModel", bound=SQLModel)


class GetListRequest(BaseModel):
    """
    Supports dynamic field filtering via `<field>__<operator>` query parameters and ordering via the `sort` parameter.

    Filter Operators:
        - `eq` (or omitted/empty): Equal to (`field == value`).
        - `ne`: Not equal to (`field != value`).
        - `lt`: Less than (`field < value`).
        - `lte`: Less than or equal to (`field <= value`).
        - `gt`: Greater than (`field > value`).
        - `gte`: Greater than or equal to (`field >= value`).
        - `in`: Contained in a list of values (`field.in_(value)`).
        - `nin`: Not contained in a list of values (`field.not_in(value)`).

    Sorting:
        - `sort`: Expected as `<field>__asc` or `<field>__desc`.
            If the direction is not `asc` (or defaults per implementation), descending order is applied.
    """

    not_filter_key: ClassVar[set[str]] = {"page_size", "page_number", "limit", "offset", "sort"}

    page_size: int = Field(ge=1, le=100, default=10)
    page_number: int = Field(ge=1, default=1)

    @computed_field
    @property
    def limit(self) -> int:
        return self.page_size

    @computed_field
    @property
    def offset(self) -> int:
        return (self.page_number - 1) * self.page_size

    def apply_stmt(self, model: type[TModel], stmt: SelectOfScalar[TModel] | None = None) -> SelectOfScalar[TModel]:
        # Select all from model
        stmt = select(model) if stmt is None else stmt

        # Get model fields
        request_queries = list(type(self).model_fields)

        # Apply filter
        stmt = self._handle_filter(model, stmt, request_queries)

        # Apple sort
        stmt = self._handle_sort(model, stmt)

        # Apple limit offset
        return stmt.limit(self.limit).offset(self.offset)

    def _handle_filter(
        self, model: type[TModel], stmt: SelectOfScalar[TModel], request_queries: list[str]
    ) -> SelectOfScalar[TModel]:
        for query in request_queries:
            value = getattr(self, query, None)

            # Ignore special key and not set value
            if query in self.not_filter_key or value is None:
                continue

            _query = query.split("__")

            try:
                field = getattr(model, _query[0])
            except AttributeError:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=f"Query field not allowed: {query}"
                )

            # Default operator is equal
            operator = _query[1] if len(_query) > 1 else "eq"

            match operator:
                case "eq":
                    stmt = stmt.where(field == value)
                case "ne":
                    stmt = stmt.where(field != value)
                case "lt":
                    stmt = stmt.where(field < value)
                case "lte":
                    stmt = stmt.where(field <= value)
                case "gt":
                    stmt = stmt.where(field > value)
                case "gte":
                    stmt = stmt.where(field >= value)
                case "in":
                    stmt = stmt.where(field.in_(value))
                case "nin":
                    stmt = stmt.where(field.not_in(value))
                case _:
                    raise HTTPException(
                        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, detail=f"Operator not allowed: {query}"
                    )

        return stmt

    def _handle_sort(self, model: type[TModel], stmt: SelectOfScalar[TModel]) -> SelectOfScalar[TModel]:
        sort_value: str | None = getattr(self, "sort", None)

        if sort_value:
            _sort_value = sort_value.split("__")

            try:
                field = getattr(model, _sort_value[0])
            except AttributeError:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                    detail=f"Sort field not allowed: {sort_value}",
                )

            # Default direction is asc
            direction = _sort_value[1] if len(_sort_value) > 1 else "asc"

            match direction:
                case "asc":
                    stmt = stmt.order_by(field.asc())
                case "desc":
                    stmt = stmt.order_by(field.desc())
                case _:
                    raise HTTPException(
                        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                        detail=f"Sort direction not allowed: {sort_value}",
                    )

        return stmt


class GetListResponse[T](BaseModel):
    data: list[T]

    page_size: int
    page_number: int

    total_items: int

    @computed_field
    @property
    def total_pages(self) -> int:
        return math.ceil(self.total_items / self.page_size)

    @computed_field
    @property
    def has_next(self) -> bool:
        return self.page_number < self.total_pages

    @computed_field
    @property
    def has_previous(self) -> bool:
        return self.page_number > 1
