# expect: error asdict() is not supported yet
from dataclasses import dataclass, asdict

@dataclass
class P:
    x: int

print(asdict(P(1)))
