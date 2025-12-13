def function(*args):
    print(args)
    sum = 0
    for num in args:
        sum += num
    return sum

print(function(1, 2, 3))
print(function(1, 2, 3, 4, 5))
print(function(1, 2, 3, 4, 5, 6, 7, 8, 9, 10))

def profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

profile(name="Аня", age=25, city="Москва")
