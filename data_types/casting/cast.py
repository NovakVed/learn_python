# int() - constructs an integer number from an integer literal, a float literal (by removing all decimals), or a string literal (providing the string represents a whole number)
# float() - constructs a float number from an integer literal, a float literal or a string literal (providing the string represents a float or an integer)
# str() - constructs a string from a wide variety of data types, including strings, integer literals and float literals

floaty = 1.5
print("int cast: ", int(floaty))
print("str cast: ", str(floaty))

inty = 1
print("float cast: ", float(inty))
print("str cast: ", str(inty))

str = "1"
print("int cast: ", int(str))
print("float cast: ", float(str))
