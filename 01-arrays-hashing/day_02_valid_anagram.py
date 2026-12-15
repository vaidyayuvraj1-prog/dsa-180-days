# Problem: Valid Anagram (LeetCode 242)
# Pattern: Arrays & Hashing (Frequency Hash Map)
# Time Complexity: O(n) | Space Complexity: O(1)

def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1

    for ch in t:
        if ch not in count or count[ch] == 0:
            return False
        count[ch] -= 1

    return True

if __name__ == "__main__":
    print(is_anagram("anagram", "nagaram"))  # True
    print(is_anagram("rat", "car"))          # False
