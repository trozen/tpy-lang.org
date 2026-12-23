# expect: error astuple() is not supported yet
from dataclasses import dataclass, astuple

@dataclass
class P:
    x: int

print(astuple(P(1)))
