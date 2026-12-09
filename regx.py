import re

pattern = r"^Hello"
text1 = "Hello, World!"
text2 = "World!, Hello"
match1 = re.match(pattern,text1)
match2 = re.match(pattern,text2)
print(f"Found : {bool(match1)}")
print(f"Found : {bool(match2)}")

import re
pattern = r"Batman|Superman"
text = "I have met batman."
match = re.search(pattern,text)
print(f"Match Found : {bool(match)}")

# match found lookahed
import re
pattern = r"foo(?=bar)"
text = "foobar"
match = re.search(pattern,text)
print(f"Match Found : {bool(match)}")

# Positive lookbehind: match digits preceded by a dollar sign
text = "price is $500 and $1000"
pattern = r"(?<=\$)\d+"
result = re.findall(pattern, text)
print(result)

# Email validation
pattern = r"^[a-zA-Z0-9._+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z0-9.-]+$"

text = "ironman@starkindustries.com"
match = re.match(pattern, text)
print(f"Input: {text}\nValid Email: {bool(match)}")

text = "ironman#starkindustries.com"
match = re.match(pattern, text)
print(f"Input: {text}\nValid Email: {bool(match)}")


# Special characters
r'''
'.'  -> Any single character except newline
'^'  -> Start of a string
'$'  -> End of a string
'*'  -> Zero or more occurrences
'+'  -> One or more occurrences
'?'  -> Zero or one occurrence
'|'  -> OR operator
'[]' -> Character set
'[^]' -> Character exclusion
'()' -> Capturing group
'{}' -> Number of occurrences
'\'  -> Escape special characters
'\d' -> Any digit
'\w' -> Any word character
'\s' -> Any whitespace character

Character classes:
'[abc]'   -> Any one of the characters a, b, or c
'[a-z]'   -> Any lowercase letter from a to z
'[A-Z]'   -> Any uppercase letter from A to Z
'[0-9]'   -> Any digit from 0 to 9
'[^abc]'  -> Any character except a, b, or c
'\D'      -> Any non-digit character
'\W'      -> Any non-word character
'\S'      -> Any non-whitespace character

Quantifiers:
'*'       -> Zero or more occurrences of the preceding item
'+'       -> One or more occurrences of the preceding item
'?'       -> Zero or one occurrence of the preceding item
'{n}'     -> Exactly n occurrences of the preceding item
'{n,}'    -> At least n occurrences of the preceding item
'{n,m}'   -> Between n and m occurrences of the preceding item
'(?<=...)' -> Positive lookbehind: preceding pattern must match
'(?<!...)' -> Negative lookbehind: preceding pattern must not match
'''
