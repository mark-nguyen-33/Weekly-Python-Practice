# Problem: Write a function longest_unique(text) that returns the length of the longest contiguous substring that has no repeated characters.

def longest_unique(text : str) -> int:
    current_chain : dict[str, int] = {} # The key is a single character and the value is the index of the character
    current_length : int = 0
    longest_length : int = 0
    i : int = 0
    current_start : int = 0

    def shift_start(starting_index : int):
        nonlocal current_length
        nonlocal i
        nonlocal current_start
        current_length = i - starting_index
        current_start = starting_index

    def is_new_character(char : str):
        nonlocal current_chain
        return current_chain.get(char, -1) < current_start

    def add_to_chain(char : str, index : int):
        nonlocal current_chain
        nonlocal current_length
        current_chain[char] = index
        current_length += 1

    def update_longest():
        nonlocal longest_length
        nonlocal current_length
        longest_length = max(longest_length, current_length)

    while i < len(text):
        if is_new_character(text[i]): 
            add_to_chain(text[i], i)
            i += 1
        else: 
            update_longest()
            shift_start(current_chain[text[i]] + 1)
    update_longest()
    return longest_length

def longest_unique_substring(text : str) -> str:
    current_chain : dict[str, int] = {} # The key is a single character and the value is the index of the character
    current_length : int = 0
    longest_length : int = 0
    output : str = ""
    i : int = 0

    def backtrack(starting_index : int):
        nonlocal current_length
        nonlocal current_chain
        nonlocal i
        current_length = 0
        current_chain.clear()
        i = starting_index

    def is_new_character(char : str):
        nonlocal current_chain
        return current_chain.get(char, -1) == -1

    def add_to_chain(char : str, index : int):
        nonlocal current_chain
        nonlocal current_length
        current_chain[char] = index
        current_length += 1

    def update_longest():
        nonlocal longest_length
        nonlocal current_length
        nonlocal output
        if current_length > longest_length:
            longest_length = current_length
            start : int = min(current_chain.values())
            end : int = max(current_chain.values()) + 1
            output = text[start:end]

    while i < len(text):
        if is_new_character(text[i]): 
            add_to_chain(text[i], i)
            i += 1
        else: 
            update_longest()
            backtrack(current_chain[text[i]] + 1)
    update_longest()
    return output


print("Spec examples")
print(longest_unique("abcabcbb"), "expected 3")
print(longest_unique("bbbbb"), "expected 1")
print(longest_unique("pwwkew"), "expected 3")
print(longest_unique(""), "expected 0")
print(longest_unique("abba"), "expected 2")

print("Edge cases")
print(longest_unique("a"), "expected 1")
print(longest_unique("abcdef"), "expected 6")
print(longest_unique("aab"), "expected 2")
print(longest_unique("dvdf"), "expected 3")
print(longest_unique("tmmzuxt"), "expected 5")
print(longest_unique("abcb"), "expected 3")
print(longest_unique("AaBb"), "expected 4")
print(longest_unique("a b a"), "expected 3")
print(longest_unique("abcabcdeabc"), "expected 5")

print("Bonus: longest_unique_substring")
print(longest_unique_substring("abcabcbb"), "expected abc")
print(longest_unique_substring("bbbbb"), "expected b")
print(longest_unique_substring("pwwkew"), "expected wke")
print(longest_unique_substring(""), "expected (empty string)")
print(longest_unique_substring("abba"), "expected ab")
print(longest_unique_substring("dvdf"), "expected vdf")
print(longest_unique_substring("tmmzuxt"), "expected mzuxt")