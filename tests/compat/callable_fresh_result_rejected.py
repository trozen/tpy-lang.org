# expect: error returns a borrow
from typing import Callable

class P:
    n: int
    def __init__(self, n: int):
        self.n = n

def use(f: Callable[[int], P]) -> int:
    return f(3).n

print(use(lambda k: P(k)))
