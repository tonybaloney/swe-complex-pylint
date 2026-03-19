"""Regression test for https://github.com/pylint-dev/pylint/issues/10711
and https://github.com/pylint-dev/pylint/issues/10790."""

# pylint: disable=missing-class-docstring, missing-function-docstring, too-few-public-methods

from dataclasses import dataclass
from typing import ClassVar, Final

module_snake_case_constant: Final[int] = 42  # [invalid-name]
MODULE_UPPER_CASE_CONSTANT: Final[int] = 42


def function() -> None:
    function_snake_case_constant: Final[int] = 42
    FUNCTION_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
    print(function_snake_case_constant, FUNCTION_UPPER_CASE_CONSTANT)


@dataclass
class DataClass:
    # Final fields in dataclasses are still instance attributes, not class constants
    field_snake_case: Final[int] = 42
    FIELD_UPPER_CASE: Final[int] = 42
    # ClassVar in dataclasses are not fields
    CLASS_VAR_UPPER: ClassVar[Final[int]] = 42

    def method(self) -> None:
        method_snake_case_constant: Final[int] = 42
        METHOD_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
        print(method_snake_case_constant, METHOD_UPPER_CASE_CONSTANT)


class RegularClass:
    # Final in non-dataclass classes are class constants
    snake_case_const: Final[int] = 42  # [invalid-name]
    UPPER_CASE_CONST: Final[int] = 42
