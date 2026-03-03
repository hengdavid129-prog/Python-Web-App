# 1. Returning multiple values from functions: Tuples are perfect for function that need to return multiple values.

# def get_user_info():
#     name = "David"
#     age = 12
#     city = 'pp'

#     return name, age, city

# tuple_value = get_user_info()

# user_name, user_age, user_city = get_user_info()

# print(get_user_info())
# print(user_name, user_age, user_city)

# 2. Using as dictionary keys: Because tuple are immutable

locations = {
    (40.7128, -74.0060): "New York",
    (51.5074, -0.1278): "London",
    (35.6762, 139.6503): "Tokyo"
}