1 - misol
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x ** 2, numbers))
print(result)

2 - misol
str_upper = ["salom", "dunyo", "hayr"]
result = list(map(lambda x:x.upper(), str_upper))
print(result)

3 - misol
numbers = [1, 2, 3, 4, 5]
result = list(map(lambda x: x * 2, numbers))
print(result)

4 - misol
str_len = ["salom", "dunyo", "hayr"]
result = list(map(lambda x: len(x), str_len))
print(result)

5 - misol
words1 = ["salom"]
words2 = ["hayr"]
result = list(map(lambda x, y: x + y, words1,words2 ))
print(result)
