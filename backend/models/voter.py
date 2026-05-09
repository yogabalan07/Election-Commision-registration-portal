from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class Voter:
    id: Optional[int] = None
    full_name: str = ""
    aadhaar: str = ""
    phone: str = ""
    email: str = ""
    age: int = 0
    gender: str = ""
    address: str = ""
    constituency: str = ""
    booth_number: str = ""
    status: str = "pending"

    def to_dict(self):
        return asdict(self)
