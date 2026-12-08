#!/bin/python3

import os

# Counts how many times each query string appears in stringList
# Time: O(N + Q), Space: O(N) for the frequency map
def matchingStrings(stringList, queries):
    frequency = {}

    for s in stringList:                # count every string once
        frequency[s] = frequency.get(s, 0) + 1

    # each lookup is O(1) on average
    return [frequency.get(query, 0) for query in queries]


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())
    stringList = [input() for _ in range(n)]

    q = int(input().strip())
    queries = [input() for _ in range(q)]

    result = matchingStrings(stringList, queries)

    fptr.write('\n'.join(map(str, result)) + '\n')
    fptr.close()
