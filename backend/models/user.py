from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class User:
    id: Optional[int] = None
    username: str = ""
    role: str = "registrar"
    full_name: str = ""
    email: str = ""
    active: int = 1

    def to_dict(self):
        return asdict(self)
