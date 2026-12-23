# expect: ok
from typing import ClassVar, Final
from tpy import int32

LIMIT: Final = 5

class Config:
    RETRIES: ClassVar = 3

def main():
    limit: int32 = LIMIT
    xs: list[_] = [1, 2]
    ys: dict[str, _] = {"a": 1.5}
    print(limit, Config.RETRIES, xs, ys)

main()
