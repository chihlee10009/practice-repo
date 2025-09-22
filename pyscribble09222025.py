#create first program "hello world"
print("hello world")

#print numbers from [2, 200) using a loop
for i in range(2, 200):
    print(i)

#use a while loop
i = 2
while i < 200:
    print(i)
    i += 1

#use "RECURSION" a function to print the numbers [2, 200) without using a loop 
def numbers_to_print(num):
    if num < 200:
        print(num)
        num += 1
        numbers_to_print(num)       
    return num
numbers_to_print(2)

#set up a python string variable that can be a sentence
string1 = "Someone has the case of the mondays"
#print using a loop all the consonants and skip printing the vowels, vowels don't include y
vowels = "aeiou"
for i in range(len(string1)):
    if string1[i] in vowels:
        pass
    else:
      print(string1[i])

#preferred solution:
for letter in string1:
    if letter not in vowels:
        print(letter)


