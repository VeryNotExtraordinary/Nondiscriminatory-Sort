"""Handles Sequence objects. """

from collections.abc import Sequence
import builtins
from unitnumify import unitNumify
import numify

def numifySequence(object: Sequence | set) -> int | float:
    value = 0
    for el in object:
        match type(el):
            case builtins.set:
                value += numify.numify(list(el))  # temporary convert to list because sets are not indexable
            case builtins.list:
                value += numify.numify(el)
            case builtins.tuple:
                value += numify.numify(el)
            case builtins.str:
                value += unitNumify(el)    # every value returned recursively by a string will remain type string, causing an infinite loop
            case _:
                value += numify.numify(el)
    return value