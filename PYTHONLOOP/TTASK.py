#create a list of 10 number find large and small
list = [10, 20, 5, 40, 15, 30, 8, 50, 25, 35]

large = list[0]
small = list[0]

for i in list:
    if i > large:
        large = i
    if i < small:
        small = i

print("Largest number:", large)
print("Smallest number:", small)

#find the sum of all number in a list
a = [10, 20, 30, 40, 50, 5, 15, 25, 35, 45]

sum = 0

for i in a:
    sum = sum + i

print("Sum of all numbers:", sum)

#count how many time a particular number appear in a list

a = [10, 20, 10, 30, 10, 40, 50, 10, 20, 30]

n = int(input("Enter a number: "))

count = 0

for i in a:
    if i == n:
        count = count + 1

print("Number of times appeared:", count)

#remove duplicate element from list

a = [10, 20, 10, 30, 20, 40, 50, 30]

b = []

for i in a:
    if i not in b:
        b.append(i)

print("List after removing duplicates:", b)
#reverse a list without using reverse
a = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

b = []

for i in a:
    b.insert(0, i)

print("Reversed list:", b)