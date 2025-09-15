greeting = "Hello, world!"
print(greeting)

print(greeting[0])
print(greeting[7])

print("Length of greeting:", len(greeting))

print(greeting[0:5])
print(greeting[7:])

print(greeting.upper())

words = greeting.split(", ")
print(words)

joined = "-".join(words)
print(joined)
