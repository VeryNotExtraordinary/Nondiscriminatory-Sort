"""Numifies objects that are not already numbers. """

import builtins
from typing import Any
from collections.abc import Sequence, Mapping, ValuesView
from unitnumify import unitNumify
from numifysequence import numifySequence
from numifymapping import numifyMapping
from numifyvaluesview import numifyValuesView
from numifymysterytype import numifyMysteryType

PRIMITIVE_TYPES = (builtins.int, builtins.float, builtins.str, builtins.bool, type(None))  # just learned python doesn't actually have primitive types...
                                                                                           # ...might change the name later


def numify(object: Any, keys: bool=False) -> int | float:  # in python, object is 'obj', so naming the param 'object' should be fine... probably
    value = 0
    if (isinstance(object, Sequence) or (type(object) is builtins.set)):
        value += numifySequence(object)  # the function temporarily converts sets to lists (which are Sequence) for purposes of comparison,
                                         # and the original set stays a set
    elif (isinstance(object, Mapping)):
        value += numifyMapping(object, keys)

    elif (isinstance(object, ValuesView)):
        value += numifyValuesView(object)

    # to handle primitive type objects passed to numify
    elif (isinstance(object, PRIMITIVE_TYPES)):
        return unitNumify(object)         # early return because a single value (e.g., False) doesn't require recursive summing

    else:
        result = numifyMysteryType(object)
        if isinstance(result, (builtins.int | builtins.float)):
            value += result
        else:
            pass
    return value