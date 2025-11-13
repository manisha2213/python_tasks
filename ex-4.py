words = ["apple", "banana", "cherry", "grape"]
vowels = "aeiouAEIOU"

vowel_count = {word: sum(1 for ch in word if ch in vowels) for word in words}

print("Vowel count dictionary:", vowel_count)



synopses:

Ex–4: Dictionary Comprehension
A list of words is processed to count the number of vowels in each word. The results are stored in a dictionary where each word acts as a key and its vowel count as the value. This exercise demonstrates dictionary comprehension and string iteration in Python.

