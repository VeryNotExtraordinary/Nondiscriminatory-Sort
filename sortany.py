"""A sort function that doesn't discriminate unless discrimination is requested. """

from typing import Any
from collections.abc import Sequence
from numify import numify

def sortAny(elements: list[Any], reverse: bool=False, typesafe :bool=False, inplace: bool=True) -> Sequence | None:  #  inplace  -> like python's sort() and sorted(), but with an inplace toggle instead of two separate functions
                                                                                                                        #  typesafe -> toggling to True will cause non-comparable objects to trigger a TypeError (standard python behavior)
                                                                                                                        #  reverse  -> same as python's reverse, with the same default (False)
    if not inplace:                 # if inplace is toggled off,
        elements = elements.copy()  # create a copy of the passed list instead of modifying the original
    done = False
    bottom = len(elements)

    if reverse:
        while (bottom > 0) and (not done):  # exit loop if there's nothing left to compare (requires at least 2 elements) or when sorting is done
            swapped = False
            for i in range(0, (bottom - 1)):
                if typesafe:
                    if elements[i + 1] > elements[i]:
                        elements[i], elements[i + 1] = elements[i + 1], elements[i]  # swap if the next element's value is less than the current element's value
                        swapped = True
                else:
                    if numify(elements[i + 1]) > numify(elements[i]):
                        elements[i], elements[i + 1] = elements[i + 1], elements[i]
                        swapped                      = True
            if not swapped:
                done = True           # sequence is sorted if iteration completes with no swaps. exit both inner and outer loops
            bottom -= 1               # every iteration, decrease end index by 1
        return elements      # early return to prevent the below while loop from also running

    while (bottom > 0) and (not done):   # same thing, but with the reverse condition flipped
        swapped = False
        for i in range(0, (bottom - 1)):
            if typesafe:
                if  elements[i + 1] < elements[i]:
                    elements[i], elements[i + 1] = elements[i + 1], elements[i]
                    swapped = True
            else:
                if numify(elements[i + 1]) < numify(elements[i]):
                    elements[i], elements[i + 1] = elements[i + 1], elements[i]
                    swapped = True
        if not swapped:
            done = True
        bottom -= 1
    return elements