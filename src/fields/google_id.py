from typing import Annotated

from pydantic import Field

GoogleIDField = Annotated[
    str,
    Field(
        title="Google ID",
        description="Unique user identifier provided by Google (OIDC sub).",
        examples=["123456789012345678901"],
    ),
]
