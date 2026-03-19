"""Regression test for https://github.com/pylint-dev/pylint/issues/10711."""

# pylint: disable=missing-class-docstring, missing-function-docstring, too-few-public-methods

from dataclasses import dataclass, field
from typing import ClassVar, Final

module_snake_case_constant: Final[int] = 42  # [invalid-name]
MODULE_UPPER_CASE_CONSTANT: Final[int] = 42


def function() -> None:
    function_snake_case_constant: Final[int] = 42
    FUNCTION_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
    print(function_snake_case_constant, FUNCTION_UPPER_CASE_CONSTANT)


# In a dataclass, Final-annotated fields without ClassVar are instance
# attributes and should NOT be treated as class constants (see #10797).
@dataclass
class DataClass:
    instance_constant: Final[int]
    instance_constant_with_default: Final[int] = 42
    instance_constant_with_field: Final[int] = field(default=42)
    CLASS_CONSTANT: ClassVar[Final] = 42
    CLASS_UPPER_CASE_CONSTANT: Final[int] = 42

    def method(self) -> None:
        method_snake_case_constant: Final[int] = 42
        METHOD_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
        print(method_snake_case_constant, METHOD_UPPER_CASE_CONSTANT)


# In a regular (non-dataclass) class, Final-annotated attributes are still
# treated as class constants.
class RegularClass:
    class_snake_case_constant: Final[int] = 42  # [invalid-name]
    CLASS_UPPER_CASE_CONSTANT: Final[int] = 42

    def method(self) -> None:
        method_snake_case_constant: Final[int] = 42
        METHOD_UPPER_CASE_CONSTANT: Final[int] = 42  # [invalid-name]
        print(method_snake_case_constant, METHOD_UPPER_CASE_CONSTANT)
