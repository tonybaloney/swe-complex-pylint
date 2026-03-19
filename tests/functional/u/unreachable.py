# pylint: disable=missing-docstring, broad-exception-raised, too-few-public-methods, redefined-outer-name
# pylint: disable=consider-using-sys-exit, protected-access, import-outside-toplevel, unused-argument

import os
import signal
import sys
from typing import NoReturn

def func1():
    return 1
    print('unreachable') # [unreachable]

def func2():
    while 1:
        break
        print('unreachable') # [unreachable]

def func3():
    for i in (1, 2, 3):
        print(i)
        continue
        print('unreachable') # [unreachable]

def func4():
    raise Exception
    return 1 / 0 # [unreachable]


# https://github.com/pylint-dev/pylint/issues/4698
def func5():
    """Empty generator functions should be allowed."""
    return
    yield

def func6():
    """Add 'unreachable' if yield is followed by another node."""
    return
    yield
    print("unreachable")  # [unreachable]

def func7():
    sys.exit(1)
    var = 2 + 2  # [unreachable]
    print(var)

def func8():
    signal.signal(signal.SIGTERM, lambda *args: sys.exit(0))
    try:
        print(1)
    except KeyboardInterrupt:
        pass

class FalseExit:
    def exit(self, number):
        print(f"False positive this is not sys.exit({number})")

def func_false_exit():
    sys  = FalseExit()
    sys.exit(1)
    var = 2 + 2
    print(var)

def func9():
    os._exit()
    var = 2 + 2  # [unreachable]
    print(var)

def func10():
    exit()
    var = 2 + 2  # [unreachable]
    print(var)

def func11():
    quit()
    var = 2 + 2  # [unreachable]
    print(var)

incognito_function = sys.exit  # pylint: disable=invalid-name
def func12():
    incognito_function()
    var = 2 + 2  # [unreachable]
    print(var)

def func13():
    def inner() -> NoReturn:
        while True:
            pass

    inner()
    print("unreachable")  # [unreachable]

async def func14():
    async def inner() -> NoReturn:
        while True:
            pass

    await inner()
    print("unreachable")  # [unreachable]

async def func15():
    async def inner() -> NoReturn:
        while True:
            pass

    coro = inner()
    print("reachable")
    await coro


# Test that overload stubs with NoReturn don't cause false positives
# https://github.com/pylint-dev/pylint/issues/10795
def func16():
    from typing import Literal, overload

    @overload
    def create_client(version: int = ...) -> NoReturn: ...

    @overload
    def create_client(version: Literal[2] = ...) -> int: ...

    def create_client(version: int = 2) -> int:
        return 1

    create_client(version=2)
    print("reachable")


# But all-overload + implementation NoReturn should still be detected
def func17():
    from typing import overload

    @overload
    def always_fails(code: int) -> NoReturn: ...

    @overload
    def always_fails(code: str) -> NoReturn: ...

    def always_fails(code: int | str) -> NoReturn:
        raise SystemExit(code)

    always_fails(1)
    print("unreachable")  # [unreachable]
