numbers = [1,2,3,4,5,6]
result = [
    "Even" if number% 2==0 else"Odd"
    for number in numbers
]

print(result)

#Pass/Fail
numbers = [90,35,45,76,23,87]
result = [
    "Pass" if number>=35 else "Fail"
    for number in numbers
]

print(result)

#for loop in the list(even/odd)
numbers = [1, 2, 3, 4, 5, 6]
odd_numbers = [
    number
    for number in numbers
    if number % 2 != 0

]
print(odd_numbers)

#woera

words = ["Python","Java","Programming","SQL","Javascrpit"]
long_words = [
    word
    for word in words
    if len(word)>5
]
print(long_words)