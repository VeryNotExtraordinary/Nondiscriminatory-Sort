"""Handles ValuesView objects (the result of Python's dict.values() function) """

from collections.abc import ValuesView
import numify

def numifyValuesView(object: ValuesView) -> int | float:
    return sum(numify.numify(el) for el in object)