"""Handles values outside data structures"""

import builtins
import types
from typing import Any

def unitNumify(el: Any) -> int | float:
    if (type(el) is builtins.int) or (type(el) is builtins.float):
        return el    # already accepts operands `<` and `>` --- nothing needs to be done
    value = 0
    match type(el):
        case builtins.bool:
            value += int(el)                            # bool is a subtype of int -> just return as int
        case builtins.str:
            value += (sum(ord(char) for char in el))    # sum str directly to avoid generating a list of strings / importing the array module
        case types.NoneType:
            value += 0                                  # False is 0, [] is 0, "" is 0. every falsy object is 0. so None will also be 0.
    return value