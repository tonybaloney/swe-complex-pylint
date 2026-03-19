"""Regression test for https://github.com/pylint-dev/pylint/issues/10711
and https://github.com/pylint-dev/pylint/issues/10790."""

# pylint: disable=missing-class-docstring, missing-function-docstring, too-few-public-methods

from dataclasses import dataclass
from typing import Final

module_snake_case_constant: Final[int] = 42  # [invalid-name]
MODULE_UPPER_CASE_CONSTANT: Final[int] = 42


def function() -> None:
    function_snake_case_constant: Final[int] = 42
    FUNCTION_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
    print(function_snake_case_constant, FUNCTION_UPPER_CASE_CONSTANT)


@dataclass
class DataClass:
    # Dataclass fields with Final should NOT be treated as class constants
    dataclass_snake_case_field: Final[int] = 42
    DATACLASS_UPPER_CASE_FIELD: Final[int] = 42

    def method(self) -> None:
        method_snake_case_constant: Final[int] = 42
        METHOD_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
        print(method_snake_case_constant, METHOD_UPPER_CASE_CONSTANT)


class RegularClass:
    # Final in a regular class should still require UPPER_CASE
    class_snake_case_constant: Final[int] = 42  # [invalid-name]
    CLASS_UPPER_CASE_CONSTANT: Final[int] = 42
