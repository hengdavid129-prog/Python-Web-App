# Regular function
def add(x, y):
    return x + y

# Lamda equivalent
add_lamda = lambda x, y : x + y
print(add(5, 3)) #8
print(add_lamda(5, 3)) # 8

minus_lambda = lambda x, y: x - y
print(minus_lambda(5, 3))