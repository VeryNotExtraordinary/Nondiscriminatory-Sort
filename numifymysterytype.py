"""A final attempt at summing the passed object before giving up. """

from typing import Any
import numify

def numifyMysteryType(object: Any) -> int | float | None:
    value = 0
    print(f"\nHey, you forgot to add type {type(object)}.")
    print("Attempting to numify anyway... \n")
    try:
        try:
            value += sum(numify.numify(el) for el in object)  # TypeError risk: {type} object is not iterable
            print("Numify successful! ")
            return value
        except (TypeError):
            value += numify.numify(object)                     # if object is not iterable:
            print("Numify successful!\n")               # pass it directly to numify, which should then pass it to unitNumify,
            return value                                # which should send an int or float back up the function call chain
    except (TypeError):
        print("Numify failed.\n")          # if the operation still triggers a TypeError, the object's type has unique
        return None                        # properties that numify and unitNumify didn't account for (e.g., a non-iterable + non-set collection)
    except (Exception) as e:
        print(f"\nSomething moderately problematic occurred.\nHere's a clue as to what it was: {e}\n")  # no idea what could happen to trigger this,
        print("Numify failed.\n")                                                                       # but it's here just in case
        return None