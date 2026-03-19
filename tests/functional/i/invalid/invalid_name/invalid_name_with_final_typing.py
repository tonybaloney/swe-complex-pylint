"""Regression test for https://github.com/pylint-dev/pylint/issues/10711
and https://github.com/pylint-dev/pylint/issues/10797."""

# pylint: disable=missing-class-docstring, missing-function-docstring, too-few-public-methods

from dataclasses import dataclass, field
from typing import ClassVar, Final

module_snake_case_constant: Final[int] = 42  # [invalid-name]
MODULE_UPPER_CASE_CONSTANT: Final[int] = 42


def function() -> None:
    function_snake_case_constant: Final[int] = 42
    FUNCTION_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
    print(function_snake_case_constant, FUNCTION_UPPER_CASE_CONSTANT)


@dataclass
class Class:
    # In a dataclass, Final without ClassVar is an instance field, not a class constant.
    instance_constant: Final[int] = 42
    instance_constant_with_field: Final[int] = field(default=42)
    CLASS_UPPER_CASE_CONSTANT: Final[int] = 42

    # ClassVar[Final] is a true class constant in a dataclass.
    CLASS_CONST: ClassVar[Final] = 42

    def method(self) -> None:
        method_snake_case_constant: Final[int] = 42
        METHOD_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
        print(method_snake_case_constant, METHOD_UPPER_CASE_CONSTANT)


class NonDataclass:
    class_snake_case_constant: Final[int] = 42  # [invalid-name]
    CLASS_UPPER_CASE_CONSTANT: Final[int] = 42
