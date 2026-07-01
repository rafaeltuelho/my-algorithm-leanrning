from collections.abc import Iterable
# fruit = "Orange"
# count = 2

# print(f"{fruit = }")
# print(f"{count = }")

# my_map = Iterable[tuple[str, str]]
# my_map = [
#     ("Apple", 1),
#     ("Banana", 2),
#     ("Avocado", 3),
# ]
# print(f"{my_map = }")

# for fruit, count in my_map:
#     print(f"-> {fruit = }")
#     print(f"--> {count = }")

# fruits_only = [f_dict[0] for f_dict in my_map]
# print(f"{fruits_only = }")

# prompt=("Please describe the image using the text above as additional context. "
#         "Additionally, if only the image contains a chart (like bar chat, pie chat, line chat, etc.), "
#         "please try to extract a list of data points (percentages, numbers, etc) that are depicted in the chart. "
#         "Also, based on the type of information extracted, "
#         "when applicable try to summarize it using bullet points or even a tabular representation using markdown if possible."
#       )

# print(f"{prompt = }")

# Two sum
nums = [2, 11, 7, 15, -6]
target = 9
matches = []
for i in range(len(nums)):
    for j in range(len(nums)):
        if i == j:
            continue

        _sum = nums[i] + nums[j]
        if (_sum == target):
            matches.append(i)
            matches.append(j)

print(f"Matches: {matches}") # [0, 1, 3, 4]

# Hash Map
nums = [2, 11, 7, 15, -6]
def two_sum(nums, target):
    seen = {}
    matches = []
    for i, num in enumerate(nums):
        complement = target - num
        # have I seen this complement before?
        if complement in seen:
            matches.append( [seen[complement], i] )

        # maps every number's index position
        seen[num] = i
    print(f"seen: {seen}")
    return matches

print(f"mateches: {two_sum(nums, 9)}")

# ---

#Given a string:
# s = "abcabcbb"
s = "pwwkew"
# Return the length of the longest substring that contains no repeated characters.
seq = ''
seen = {}
seq_map = {}
counter = 0
for i, e in enumerate(s):
    if e in seen:
        seq = ''.join(seen.keys())
        seq_map[seq] = len(seq)
        # reset scanning
        counter = 0
        seen = {}

    seen[e] = i
    seq += e
    counter += 1

print(f"seq map: {seq_map}; biggest seq -> {max(seq_map.values())}")

# Window slide pattern
def window_slide_sequence(s: str) -> int:
    left = 0
    right = 0
    max_len = 0
    seen = {}

    for right, char in enumerate(s):
        #is there a duplicate inside the window?
        if char in seen:
            # Is the previous occurrence of this character still inside the current window?
            if seen[char] >= left:
                # move left to right after the previous occurrence
                left = seen[char] +1

        # map the current char index
        seen[char] = right
        window_len = right - left + 1
        max_len = max(max_len, window_len)
    return max_len

s = "abba"
print(f"max_len: {window_slide_sequence(s)}")

#Exercise 2 — Valid Anagram
from collections import Counter
s = "google"
t = "gogole"

def is_an_anagram(s, t) -> bool:
    ans = Counter(s)
    ant = Counter(s)
    print(f"s: {ans}")
    print(f"t: {ant}")
    return ans == ant

print(is_an_anagram(s, t))

#Exercise 3 — Python Warmup (10 min)
# print("".join(reversed("rafael")))
from collections import defaultdict
d = defaultdict(list)
d["team"].append("Alice")
d["team"].append("Bob")

print(d["team"])

