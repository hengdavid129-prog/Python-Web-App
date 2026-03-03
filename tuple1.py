# Different ways to create tuples
# empty_tuple = ()
# single_item = (5,) # Note the comma!
# coordinates = (10, 20)
# mixed_tuple = (1, "hello", 3.14, True)
# nested_tuple = (1, (2, 3), (4, 5, 6))

# Without parentheses (tuple paking)

# point = 10, 20, 30

my_tuple = (10, 20, 30, 40)

print(my_tuple[0])
print(my_tuple[-2])
print(my_tuple[1:3])

a, b ,c , d = my_tuple #unpacking tuple
first, *middle, last = my_tuple #extended tuple

print(a)
print(b)
print(c)
print(d)

print(first)
print(middle)
print(last)

