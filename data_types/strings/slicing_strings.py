b = "Hello, World!"
print(b[2:5]) # llo Note: The first character has index 0

# NOTE: slicing is start inclusive, end exclusive
#  H  e  l  l  o,  W  o  r  l  d!
#  0  1  2  3  45  5  6  7  8  910
#        └──────┘
#        s[2:5]
# 2 → inclusive (includes index 2, l)
# 5 → exclusive (doesn't include index 5, space)

# slice from start
print(b[:5]) # Hello
print(b[0:5]) # Hello

# slice from the end
print(b[2:]) # llo, world!

#  use negative indexes to start the slice from the end of the string: 
print(b[-5:-2])