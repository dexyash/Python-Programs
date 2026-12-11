numbers = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result = [
    number
    for row in numbers
    for number in row
]

print(result)

#matrix
matrix = [
    [1, 2],
    [4, 5]
]

result = [
    number * 2
    for row in matrix
    for number in row
]

print(result)

#example

words = ["Python","Java","C++","SQL"]
first_letters = {
    word[0]
    for word in words
}

print(first_letters)