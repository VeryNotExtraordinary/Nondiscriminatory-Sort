''' ==================================================================================
======================================================================================
===   Written by: Jaella Jordan   ====================================================
===   Date......: 11/25/26        ====================================================
===   Purpose...: Sort arbitrary objects.   ==========================================
======================================================================================
================================================================================== '''

from numify import numify
from sortany import sortAny

def main():
    mess = ([5, {'a', 'A', -42}, None, 101, 9.999, True, {'blue': 92, 'red': 14}, float('-inf'), " ", False, [1, 2], ""])
    sortedMess = sortAny(mess, inplace=True)
    print(f"\nA mess:\n{mess}")
    print(f"\nSorted mess:\n{sortedMess}")
    print("\nMess objects' individual numeric representations:\n", end="")
    for (i, el) in enumerate(sortedMess):
        if (i < (len(sortedMess)) - 1):
            print(f"{numify(el)}, ", end="")
        else:
            print(numify(el))

if __name__ == "__main__":
    main()
