s = "hello world"
print(s[2:5]) # llo Note: The first character has index 0

# NOTE: slicing is start inclusive, end exclusive
#  h  e  l  l  o     w  o  r  l  d
#  0  1  2  3  4  5  6  7  8  9  10
#        └────────┘
#        s[2:5]
# 2 → inclusive (includes index 2, l)
# 5 → exclusive (doesn't include index 5, space)

# slice from start
print(s[:5]) # hello
print(s[0:5]) # hello

# slice from the end
print(s[2:]) # llo world

#  use negative indexes to start the slice from the end of the string: 
print(s[-5:-2]) # wor

# string[start:end:step]
print(s[::2])   # 'hlowrd' (every second character)
print(s[::-1])  # 'dlrow olleh' (reverses the string)
print(s[::3])   # 'hlwl'