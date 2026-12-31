import json
from datetime import datetime
from typing import Any
from uuid import UUID

import jwt


class JWTService:
    class _Encoder(json.JSONEncoder):
        def default(self, obj):
            if isinstance(obj, UUID):
                return str(obj)

            if isinstance(obj, datetime):
                return int(obj.timestamp())

            return super().default(obj)

    def __init__(self, secret_key: str, algorithm: str) -> None:
        self.secret_key = secret_key
        self.algorithm = algorithm

    def generate(self, payload: dict[str, Any]) -> str:
        return jwt.encode(payload=payload, key=self.secret_key, algorithm=self.algorithm, json_encoder=self._Encoder)

    def decode(self, token: str) -> dict[str, Any]:
        return jwt.decode(jwt=token, key=self.secret_key, algorithms=[self.algorithm])
