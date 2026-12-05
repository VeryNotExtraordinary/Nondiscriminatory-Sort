"""Verify numify's behavior. """

import numify

def testNumify():
    print(sum({1, 2, 3, 4, 5}))              # note: the sum function works on sets. enumerate also works on sets
    print(numify.numify({1, 2, 3}))
    print(numify.numify([1, 2, {3, 4}, 5]))  # should add in order: 1 + 2 + 3 + 4 + 5
    print(numify.numify(2))
    print(numify.numify(True))
    print(numify.numify([1, 2, {3, 4}, 5]))
    print(numify.numify([1, 2]))
    print(numify.numify("hello"))                    # should have
    print(numify.numify(['h', 'e', 'l', 'l', 'o']))  # the same result
    print(numify.numify([1, 2, [3, 4], 5]))
    print(numify.numify(None))
    print(numify.numify({'a': 1, 'b': 2, 'c': [3, 4], 'd': 5}, keys=True))   # adds the keys
    print(numify.numify({'a': 1, 'b': 2, 'c': [3, 4], 'd': 5}, keys=False))  # adds the values
    print(numify.numify([None, {'a': 1, 'b': 2, 'c': [3, 4], 'd': 5}, 6, 7, 8], keys=False))  # should add: 0 + 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8

if __name__ == "__main__":
    testNumify()