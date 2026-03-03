# Accessing into Dictionary
person = {"name": "Alice", "age": 30, "city": "NYC"}
print(person["name"]) #Alice

print(person.get("age")) #30
print(person.get("country", "Empty")) # Unknow (default)
country = person.get("country")
if country == None:
    country = "Empty inside IF"
print(country)
# print(person["country"]) this code will give error due to cannot find the key in dict

user = {}

# how to update add or update
user["username"] = "David"
user.update({"password": 123456, "username": "David updated", "capcha": "12345"})
# user.setdefault("username", "David") setdefault value add only the key not exist it will not update
user.setdefault("age", 10)
print(user)

# how to remove it

# removedValue = user.pop("username")
# print(removedValue)
# print(user)

# removedValue = user.popitem()
# print(removedValue)
# print(user)

# How to iterate over dictionaries

# Looping through
for key in user:
    print(f'Key is {key} Value is {user[key]}')

# Looping through items can get both key, value from item inside dictionary
print("-____________________________________")
for key, val in user.items():
    print(f'Key is {key} Value is {val}')

# Looping through dict using only value
print("-____________________________________")
for val in user.values():
    print(f'Value is {val}')
