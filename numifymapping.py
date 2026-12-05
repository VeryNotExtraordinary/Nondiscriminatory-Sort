"""Handles Mapping objects. """

import builtins
from collections.abc import Mapping
import numify

def numifyMapping(object: Mapping, keys: bool) -> int | float:
    value = 0
    match type(object):
        case builtins.dict:
            if keys:
                value += sum(numify.numify(el) for el in object)
            else:
                value += numify.numify(object.values())
        case _:                                        # all other Mapping objects get python's default behavior,
            value += sum(numify.numify(el) for el in object)  # regardless of the value of the optional argument
    return value