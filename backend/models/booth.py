from dataclasses import dataclass, asdict
from typing import Optional


@dataclass
class Booth:
    id: Optional[int] = None
    booth_number: str = ""
    name: str = ""
    constituency: str = ""
    address: str = ""

    def to_dict(self):
        return asdict(self)
