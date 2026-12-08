#!/bin/python3

import os

# Processes append (type 1) and lookup (type 2) queries on n sequences
# Time: O(N + Q), Space: O(N + Q)
def dynamicArray(n, queries):
    seqList = [[] for _ in range(n)]
    lastAnswer = 0
    answers = []

    for queryType, x, y in queries:
        idx = (x ^ lastAnswer) % n      # pick the sequence using XOR

        if queryType == 1:
            seqList[idx].append(y)
        else:
            lastAnswer = seqList[idx][y % len(seqList[idx])]
            answers.append(lastAnswer)

    return answers


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n, q = map(int, input().split())

    queries = []
    for _ in range(q):
        queries.append(list(map(int, input().split())))

    result = dynamicArray(n, queries)

    fptr.write('\n'.join(map(str, result)) + '\n')
    fptr.close()
