# #1.	Write a program to remove all duplicates from a list without using set().
l = [10,25,67,1,10,25,97,68,45,1]
result = []
for i in l:
    if i not in result:
        result.append(i)

# # 2.	Given a list of integers, rotate the list to the right by k positions.
def rotate_list(nums, k):
    k = k % len(nums)  
    return nums[-k:] + nums[:-k]

numbers = [1, 2, 3, 4, 5, 6, 7]
k = 3
print(rotate_list(numbers, k))  # Output: [5, 6, 7, 1, 2, 3, 4]


# 3.	Find the second largest and second smallest number in a list.
print("Second largest number in list: ", sorted(l)[-2])
print("Second lowest number in list: ", sorted(l)[2])

# 4.	Flatten a nested list [[1, 2], [3, 4, [5, 6]], [7]] into a single list.
def flatten_list(nested_list):
    flat = []
    for item in nested_list:
        if isinstance(item, list):
            flat.extend(flatten_list(item))  # recursive call
        else:
            flat.append(item)
    return flat

print(flatten_list([[1, 2], [3, 4, [5, 6]], [7]]))
# Output: [1, 2, 3, 4, 5, 6, 7]


# 5.	Split a list into n-sized chunks.
def split_into_chunks(lst, n):
    return [lst[i:i + n] for i in range(0, len(lst), n)]

print(split_into_chunks([1, 2, 3, 4, 5, 6, 7], 3))
# Output: [[1, 2, 3], [4, 5, 6], [7]]



# 6.	Given two lists, find all elements that are common and unique to each list.
l1 = [15, 64, 7, 346, 85, 43]
l2 = [26, 7, 69, 85, 54, 15]
print("Common elements in both lists: ", set(l1).intersection(set(l2)))
print("Unique elements in first list: ", set(l1).difference(set(l2)))
print("Unique elements in second list: ", set(l2).difference(set(l1)))

# 7.	Reverse a list in place without using built-in functions.
def reverse_in_place(lst):
    left, right = 0, len(lst) - 1
    while left < right:
        lst[left], lst[right] = lst[right], lst[left]
        left += 1
        right -= 1

nums = [1, 2, 3, 4, 5]
reverse_in_place(nums)
print(nums)
# Output: [5, 4, 3, 2, 1]

# 8.	Sort a list of tuples by the second value in each tuple.
list_of_tuples = [ (2, 84), (15, 68), (46, 24), (10, 23)]
print(sorted(list_of_tuples, key=lambda x: x[1]))


# 9.	Write a program to remove elements that appear more than once in a list.
l = [10,25,67,1,10,25,97,68,45,1]
new_l = set(l)


# 10.	Given a list of numbers, group even and odd numbers separately.
list_of_numbers = [36, 785, 674, 985, 246, 3456]
even = [i for i in list_of_numbers if i%2==0]
odd = [i for i in list_of_numbers if i%2!=0]
print("Even numbers list: ", even)
print("Odd numbers list: ", odd)

# 11.	Merge two dictionaries and add values of common keys.
a = {"a":5, "f":6, "e":9, "x":3}
b = {"w":8, "a":4, "x":5, "r":7}
merge_dict = {**a}
for i in b.items():
    if i[0] in merge_dict:
        merge_dict[i[0]] += i[1]
    else:
        merge_dict[i[0]] = i[1]
print(merge_dict)

# 12.	Create a dictionary from two lists: one containing keys and another containing values.
key = ["Apple", "Mango", "Banana", "stawberry"]
values = ["Red", "Yellow", "Yellow", "Red"]

fruit_color = dict(zip(key, values))
print(fruit_color)



# 13.	Sort a dictionary by values in ascending and descending order.
myDict = {"a":11, "b":42, "c":32, "d":78, "e":54}

ascending = dict(sorted(myDict.items(), key=lambda item: item[1]))
descending = dict(sorted (myDict.items(), key=lambda item: item[1], reverse=True))

print("Ascending order: \n", ascending)
print("Descending order: \n", descending)

# 14.	Invert a dictionary (swap keys and values). Handle duplicate values properly.
d = {'a': 1, 'b': 2, 'c': 1}
ans = {}
for i in d.items():
    if i[1] not in ans:
        ans[i[1]] = [i[0]]
    else:
        ans[i[1]].append(i[0])
print(ans)

# 15.	Write a program to find the key with the maximum value in a dictionary.
print("Key having maximum value:", sorted(myDict, key=myDict.get)[-1])

# 16.	Remove all keys with None or empty values from a dictionary.
d = {
    "a":1,
    "h":"",
    "u":None,
    "i":64
}
result = {}
for i in d.items():
    if i[1] != None and i[1] != "":
        result[i[0]] = i[1]
    
print("After removing '""' and 'None' values from dict: ",result)

# 17.	Given a dictionary of students and marks, find the average, highest, and lowest marks.
students = {
    "mahesh":65,
    "yash":84,
    "prasad":75,
    "om":64
}
marks = students.values()
average_marks = sum(marks) /len(students)
highest_mark = max(marks)
lowest_mark = min(marks)

print("average marks : ", average_marks)
print("highest mark :", highest_mark)
print("lowest mark :", lowest_mark)

# 18.	Count how many times each character appears in a string using a dictionary.
string = "Elephant"
char_count = {}
for i in string:
    if i not in char_count:
        char_count[i] = 1
    else:
        char_count[i] += 1

print("Each character count: ")
print(char_count)

# 19.	Create a nested dictionary representing a student record (name, marks, subjects) and display it neatly.
nested_dict = {
    "student1" : {
        "name" : "yash",
        "marks" : 98,
        "course" : "python"
    },
    "student2" : {
        "name" : "kartik",
        "marks" : 80,
        "course" : "java"
    }
}
print(nested_dict)

# 20.	Convert a list of tuples [(key1, val1), (key2, val2)] into a dictionary without using dict().
list_of_tuples = [(1,"a"), (2, "h"), (3, "i")]
dictionary = {}
for i in list_of_tuples:
    dictionary[i[0]] = i[1]
print(dictionary)

# 21.	Find all pairs of tuples from a list that have the same element at a given index.
t = [(1, 2), (3, 2), (4, 5), (1, 7), (3, 9)]
idx = 1
for i in range(0, len(t)):
    for j in range(i+1, len(t)):
        if t[i][idx] == t[j][idx]:
            print(t[i]), print(t[j])

# 22.	Write a program to swap two tuples without using a temporary variable.
tup1 = (1, 5, 6, 8)
tup2 = (3, 7, 6, 8)
tup1, tup2 = tup2, tup1

print(tup1)
print(tup2)

# 23.	Given a list of tuples, remove all tuples that contain duplicate elements.
tuples_list = [ (12, 3, 3), (6, 4), (61, 24, 61), (3, 4), (0, 9), (12, 3, 3), (0, 9)]
ans = [tup for tup in tuples_list if len(tup) == len(set(tup))]
print(ans)

# 24.	Find the sum of all numbers in a nested tuple structure like (1, (2, 3), (4, (5, 6))).
def sum_nested_tuple(t):
    total = 0
    for item in t:
        if isinstance(item, tuple):
            total += sum_nested_tuple(item)
        else:
            total += item
    return total

print(sum_nested_tuple((1, (2, 3), (4, (5, 6)))))
# Output: 21


# 25.	Sort a list of tuples by the sum of elements in each tuple.
tuples_list = [ (12, 3), (6, 4), (61, 24), (3, 4), (0, 9)]
d = {tup:sum(tup) for tup in tuples_list}
print(sorted(d, key=d.get))

# 26.	Convert a list of tuples to a dictionary, ignoring tuples that don't have exactly two elements.
tup = [ (1, "a"), (2, "b", "h"), (6, "i"), (8, "r"), (9, )]
ans = dict(i for i in tup if len(i) == 2)
print(ans)

# 27.	Check if two tuples are identical (same elements, same order).
one = (11, 22, 33, 44, 5)
two = (11, 22, 33, 44, 5)

print(one == two)

# 28.	Merge multiple tuples into one single tuple.
t1 = (11, 22, 33, 44)
t2 = (55, 66, 77, 88)
t3 = (99, 111, 222, 333)

singleTuple = t1 + t2 + t3
print(singleTuple)

# 29.	Given a tuple, remove all duplicate elements and return a new tuple.
nums = (12, 4, 38, 4, 61, 4, 14, 12)
nums = list(nums)
# keep last value and delete others duplicate that present before
for i in nums:
    if nums.count(i) > 1:
        nums.remove(i)

print(tuple(nums))  

# 30.	Convert a string to a tuple of characters, then back to a string.
string = "elephant"
tupleStr = tuple(string)

backToString = "".join(tupleStr)


# 31.	Count occurrences of each vowel in a given string.
string = "bigelephant"
vowels = {"a":0, "e":0, "i":0, "o":0, "u":0}
for char in string:
    if char in vowels:
        vowels[char] += 1
print(vowels)

# 32.	Remove all characters from a string except alphabets.
string = "Admin@#123.com"
ans = ""
for i in string:
    if i.isalpha():
        ans += i
print(ans)

# 33.	Find the longest word in a sentence.
sentence = "Find the longest word in a sentence"
longest_str = ""
for i in sentence.split():
    if len(i) > len(longest_str):
        longest_str = i

print(longest_str)

# 34.	Reverse the order of words in a sentence.
ans = sentence.split()
ans.reverse()
print(" ".join(ans))

# 35.	Check if a string is an anagram of another.
str1 = "tea"
str2 = "eat"
if sorted(str1) == sorted(str2):
    print(True)
else:
    print(False)

# 36.	Replace every alternate character in a string with *.
string = "character"
ans = ""
for i in string:
    if i not in ans:
        ans += i
    else:
        ans += "*"
print(ans)

# 37.	Find all substrings of a given string.
s = "substrings"
for n,i in enumerate(s[:len(s) -1]):
    print(s[:n+1])

# 38.	Check if a string has all unique characters (no repetitions).
s = "repetitions"
if len(s) == len(set(s)):
    print(True)
else:
    print(False)

# 39.	Compress a string using run-length encoding (e.g., aaabb → a3b2).
def run_length_encode(s):
    if not s:
        return ""
    encoded = ""
    count = 1
    for i in range(1, len(s)):
        if s[i] == s[i - 1]:
            count += 1
        else:
            encoded += s[i - 1] + str(count)
            count = 1
    encoded += s[-1] + str(count)
    return encoded

print(run_length_encode("aaabbvfffff"))  # Output: a3b2


# 40.	Extract all numeric digits from a string and form an integer.
s = "Admin@#65272"
ans = ""
for i in s:
    if i.isdigit():
        ans += i 
print(int(ans))

# list comprehension

# 41.	Generate a list of all numbers between 1–100 that are divisible by both 3 and 5.
num_divisible_by_5_and_3 = [num for num in range(1, 101) if num %3 == 0 and num %5 ==0]
print(num_divisible_by_5_and_3)

# 42.	Create a list of squares of even numbers from 1–20.
list_of_squares = [num* num for num in range(1, 21) if num %2 == 0]
print(list_of_squares)

# 43.	Given a string, produce a list of all uppercase letters using list comprehension.
s = "MyNameIsYash"
ans = [i for i in s if i == i.upper()]
print(ans)

# 44.	Create a list of tuples (x, x², x³) for numbers 1–10.
ans = [(i, i*i, i**3) for i in range(1, 11)]
print(ans)

# 45.	Extract all words from a sentence that start with a vowel.
sentence = "my name is yash. elephant is big animal."
for i in sentence.split():
    if i[0] in ['a', 'e', 'i', 'o', 'u']:
        print(i)

# 46.	Flatten a list of lists using list comprehension.
nested_list = [[1, 2], [3, 4, 5], [6]]
flattened = [num for sublist in nested_list for num in sublist]
print(flattened)  # Output: [1, 2, 3, 4, 5, 6]


# 47.	Generate a list of all palindromic numbers between 100 and 1000.
ans = [i for i in range(100, 1001) if str(i) == str(i)[::-1]]
print(ans)

# 48.	Create a dictionary using comprehension mapping words to their lengths.
print({i:len(i) for i in sentence.split()})

# 49.	Given a list of names, create a new list containing only names longer than 5 characters.
list_of_names = ["'yash", "abhishek", "prasad", "om"]
print([name for name in list_of_names if len(name) > 5])

# 50.	Create a matrix (list of lists) using list comprehension and compute its transpose.
# 3x3 matrix
matrix = [[i + j for j in range(3)] for i in range(3)]
print("Matrix:", matrix)

# Transpose
transpose = [[row[i] for row in matrix] for i in range(len(matrix[0]))]
print("Transpose:", transpose)


# set operations

# 11.	Find all elements that are present in exactly one of three sets.
a1 = {11, 55, 6, 75, 34}
a2 = {11, 37, 75, 34}
a3 = {55, 4, 75, 9}

print(a1 | a2 | a3)     # combine all elements 
print(a1 ^ a2 ^ a3)  # unique elements of three sets

# 12.	Find all elements that are common in all three sets.
print(a1 & a2 & a3) # common element in three sets


# 13.	Given multiple sets, find the set of elements that appear in at least two of them.
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
C = {4, 6, 7}

result = (A & B) | (B & C) | (A & C)
print(result)  # Output: {3, 4, 6}


# 14.	Given a set of numbers, split it into even and odd sets.
nums = {34, 4, 37, 6, 9, 11, 75, 55}
print("Odd set: ", {i for i in nums if i %2 !=0})
print("Even set: ", {i for i in nums if i%2 == 0})

# 15.	Find the missing elements between two sets of numbers (like missing roll numbers).
all_students = {1, 2, 3, 4, 5, 6, 7}
present_students = {2, 4, 6, 7}

missing = all_students - present_students
print("Missing roll numbers:", missing)  # Output: {1, 3, 5}


# 16.	Check if two sets are disjoint (no common elements).
print(a1.isdisjoint(a2))

# 17.	Given a sentence, find all unique words, ignoring case and punctuation.
import string

sentence = "Hello, hello! This is a test. A simple Test."
cleaned = sentence.lower().translate(str.maketrans('', '', string.punctuation))
unique_words = set(cleaned.split())

print(unique_words)
Output: {'simple', 'a', 'this', 'hello', 'is', 'test'}


# 18.	Given two sets A and B, verify the mathematical relation:
A = {1, 2, 3}
B = {2, 3, 4}

print("A is subset of B:", A.issubset(B))
print("A is superset of B:", A.issuperset(B))
print("A and B are disjoint:", A.isdisjoint(B))


# 19.	Given two lists, find which elements are present in the first list but not in the second using sets.
l1 = [14, 25, 34, 67, 85]
l2 = [85, 64, 35, 64, 14]
print(set(l1).difference(set(l2)))

# 20.	Count how many unique elements are in a list using a set.
nums = [1, 2, 2, 3, 4, 4, 5]
unique_count = len(set(nums))
print("Number of unique elements:", unique_count)  # Output: 5


# 🔹 Applied / Realistic Scenarios (21–30)

# 21.	From a list of emails, extract all unique domains (e.g., gmail.com, yahoo.com).
list_of_emails = ["yash23@gmail.com", "yash54@outlook.com", "yash897@yahoo.com"]
unique_domains = [email[email.index("@")+1 : ] for email in list_of_emails ]
print(set(unique_domains))

# 22.	Given two student groups enrolled in different subjects, find:
# o	Students taking both subjects
# o	Students taking only one subject
# o	Students taking neither (if total list is provided)
students = {"yash", "kartik", "mahesh", "mayur", "prasad", "maruti", "om"}
java = {"yash", "kartik", "mahesh"}
python = {"mahesh", "prasad", "maruti", "yash"}

print("students taking both course: ", java.intersection(python))
print("students taking only one course: ", java.symmetric_difference(python))
print("students takes neither: ", students.difference(java).difference(python))

# 23.	Write a program to check if two strings are anagrams using sets.
def are_anagrams(s1, s2):
    return set(s1.lower()) == set(s2.lower())

print(are_anagrams("listen", "silent"))  # ✅ True
print(are_anagrams("hello", "world"))    # ❌ False


# 24.	Given a list of transactions (IDs), find the IDs that occur more than once using set logic.
transactions = [101, 102, 103, 101, 104, 102, 105]

seen = set()
duplicates = set()

for t in transactions:
    if t in seen:
        duplicates.add(t)
    else:
        seen.add(t)

print("Duplicate transaction IDs:", duplicates)
#Output: {101, 102}


# 25.	Find the difference between two text files — words present in one but not the other.
# Assuming file1.txt and file2.txt exist in the same folder
file1_words = set(open("C:\\Users\\Yash Garje\\Desktop\\Python Program\\advance python\\file1.txt").read().lower().split())
file2_words = set(open("C:\\Users\\Yash Garje\\Desktop\\Python Program\\advance python\\file2.txt").read().lower().split())

difference = file1_words.symmetric_difference(file2_words)
print("Words present in one file but not the other:", difference)


# 26.	Given a nested list of items bought by different customers, find the set of all unique items sold.
purchases = [
    ["apple", "banana", "milk"],
    ["banana", "orange"],
    ["milk", "bread", "apple"]
]

unique_items = {item for sublist in purchases for item in sublist}
print("All unique items sold:", unique_items)
# Output: {'apple', 'banana', 'milk', 'bread', 'orange'}

# 27.	Generate all unique pairs (x, y) such that x is from A and y is from B, where both are sets.
A = {1, 2, 3}
B = {'a', 'b'}

pairs = {(x, y) for x in A for y in B}
print(pairs)
# Output: {(1, 'a'), (1, 'b'), (2, 'a'), (2, 'b'), (3, 'a'), (3, 'b')}


# 28.	Use set comprehension to find all perfect squares from 1–100.
perfect_squares = {x for x in range(1, 101) if int(x**0.5)**2 == x}
print("Perfect squares from 1–100:", perfect_squares)


# 29.	Write a program that takes a paragraph and returns all unique words longer than 5 letters.
import string

paragraph = "Python programming is fun and powerful for solving real world problems efficiently."
cleaned = paragraph.lower().translate(str.maketrans('', '', string.punctuation))

long_words = {word for word in cleaned.split() if len(word) > 5}
print("Unique words longer than 5 letters:", long_words)


# 30.	Implement a simple plagiarism check: Given two sentences, calculate their word overlap percentage using sets.
def plagiarism_check(s1, s2):
    words1 = set(s1.lower().split())
    words2 = set(s2.lower().split())
    
    common = words1 & words2
    overlap = (len(common) / len(words1 | words2)) * 100
    return round(overlap, 2)

text1 = "Python is a great programming language"
text2 = "Python is an amazing programming language for developers"

print("Plagiarism similarity:", plagiarism_check(text1, text2), "%")

# Advanced & Realistic Python OOP Exercises

# 1. Library Management System
# Design a class structure for a library:
# •	Classes: Book, Member, Library
# •	Implement methods to borrow, return, and search for books.
# •	Track how many books each member has borrowed (use composition or aggregation).

class Book:
    def __init__(self):
        self.book = {"The Alchemist":["Paulo Coelho",170],
               "Animal Farm":["George Orwell",190],
               "Panchatantra":["Vishnu Sharma",200],
               "Malgudi Days3":["R.K.Narayan",180]}

class Member:
    def __init__(self):
        self.member = {101 : ["yash", "8805996941", "pune"]}

class Library(Book, Member):
    def __init__(self, id, name, author, member_id, member_name, mobNo):
        Book.__init__(id, name, author)
        Library.__init__(member_id, member_name, mobNo)



# 🔹 2. Banking System
# Create classes BankAccount, SavingsAccount, and CurrentAccount.
# •	Support deposit, withdraw, and check_balance.
# •	Implement interest calculation differently in each subclass.
# •	Add validation (e.g., withdrawal > balance → raise custom exception).
# Custom Exception for insufficient balance

class InsufficientFundsError(Exception):
    def __init__(self, message="Withdrawal amount exceeds available balance"):
        super().__init__(message)


# Base Class
class BankAccount:
    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.balance += amount
        print(f"Deposited ₹{amount}. New balance: ₹{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            raise InsufficientFundsError()
        self.balance -= amount
        print(f"Withdrew ₹{amount}. Remaining balance: ₹{self.balance}")

    def check_balance(self):
        print(f"Account balance for {self.account_holder}: ₹{self.balance}")

    def calculate_interest(self):
        # Base class does not define specific interest logic
        return 0


# Subclass for Savings Account
class SavingsAccount(BankAccount):
    def calculate_interest(self):
        interest_rate = 0.04  # 4% annual interest
        interest = self.balance * interest_rate
        print(f"Interest for Savings Account: ₹{interest}")
        return interest


# Subclass for Current Account
class CurrentAccount(BankAccount):
    def calculate_interest(self):
        interest_rate = 0.02  # 2% annual interest
        interest = self.balance * interest_rate
        print(f"Interest for Current Account: ₹{interest}")
        return interest


# -------------------------------
# Example Usage
# -------------------------------
try:
    s1 = SavingsAccount("Yash", 5000)
    s1.deposit(2000)
    s1.calculate_interest()
    s1.withdraw(1000)
    s1.check_balance()

    print("\n--- Current Account ---")
    c1 = CurrentAccount("Manisha", 10000)
    c1.deposit(5000)
    c1.calculate_interest()
    c1.withdraw(18000)  # This will raise an exception

except InsufficientFundsError as e:
    print("❌ Error:", e)


# 🔹 3. E-commerce Order System
# Create classes: Product, Cart, and Order.
# •	Allow adding/removing products from cart.
# •	Calculate total with tax and discount.
# •	Implement operator overloading for + to combine carts.
# ________________________________________
# 🔹 4. Employee Hierarchy
# Build a company structure:
# •	Base class: Employee
# •	Subclasses: Manager, Developer, Intern
# •	Add methods to compute salary including bonuses or allowances.
# •	Override __str__() for meaningful object display.
# ________________________________________
# 🔹 5. Shape Area Calculator (Abstraction Example)
# Create an abstract base class Shape with an abstract method area().
# Implement subclasses:
# •	Circle, Rectangle, Triangle
# Each must implement its own area formula.
# ________________________________________
# 🔹 6. Vehicle Rental System
# Classes: Vehicle, Car, Bike, Rental.
# •	Each vehicle has a rent cost per day.
# •	Implement method to calculate rent for given number of days.
# •	Demonstrate method overriding for different vehicle types.
# ________________________________________
# 🔹 7. Student Report Card System
# •	Create class Student with attributes like name, roll, marks.
# •	Include a method to calculate grade based on marks.
# •	Implement __gt__() and __eq__() for comparing students by marks.
# ________________________________________
# 🔹 8. File Manager (Context Manager + OOP)
# Create a class FileHandler that:
# •	Opens and closes files safely using __enter__ and __exit__.
# •	Handles file errors gracefully.
# •	Logs actions performed (read/write).
# ________________________________________
# 🔹 9. Logger (Singleton Pattern)
# Implement a Logger class that ensures only one instance exists.
# •	Use the Singleton design pattern.
# •	Each log entry should include a timestamp.
# ________________________________________
# 🔹 10. Inventory Tracking
# Build a class Inventory to manage stock levels.
# •	Add methods to add, remove, and search for items.
# •	Implement private attributes and getter/setter methods (encapsulation).
# ________________________________________
# 🔹 11. ATM Machine Simulation
# Create classes: ATM, UserAccount.
# •	Authenticate users via PIN.
# •	Implement withdrawal, deposit, and balance check.
# •	Use exceptions for invalid operations (e.g., wrong PIN, insufficient funds).
# ________________________________________
# 🔹 12. Custom Exception Handling
# Define custom exceptions:
# •	LowBalanceError
# •	InvalidTransactionError
# Integrate them into a financial class that performs transactions.
# ________________________________________
# 🔹 13. Data Analytics Pipeline
# Create abstract class DataProcessor with methods:
# •	load_data()
# •	process_data()
# •	save_data()
# Implement concrete subclasses for CSVProcessor, JSONProcessor.
# ________________________________________
# 🔹 14. Game Character System
# Create base class Character and subclasses Warrior, Mage, and Archer.
# •	Each class should have unique attack methods.
# •	Use polymorphism to perform attacks dynamically.
# ________________________________________
# 🔹 15. Smart Home Automation
# Classes: Device, Light, Fan, Thermostat.
# •	Use inheritance.
# •	Implement methods like turn_on(), turn_off().
# •	Maintain a static count of active devices.
# ________________________________________
# 🔹 16. Airline Reservation System
# Classes: Flight, Passenger, Booking.
# •	Assign seats, calculate fare, and track reservations.
# •	Prevent double booking using class-level data.
# ________________________________________
# 🔹 17. Restaurant Ordering System
# Classes: MenuItem, Order, Bill.
# •	Add items to an order and calculate total bill.
# •	Implement __len__() to return total items in an order.
# •	Use class methods to count total orders made.
# ________________________________________
# 🔹 18. Employee Payroll Using Property Decorators
# Create a class Employee:
# •	Private attributes _name, _salary.
# •	Use @property and @setter to control access.
# •	Validate salary updates (e.g., no negative values).
# ________________________________________
# 🔹 19. Media Player (Polymorphism Example)
# Base class MediaFile.
# Subclasses: Audio, Video.
# •	Implement play() method differently for each type.
# •	Add support for file size and duration.
# ________________________________________
# 🔹 20. Plugin System (Dynamic Class Loading)
# Implement a base class Plugin with a method execute().
# •	Dynamically load and execute plugins (subclasses) using reflection (__subclasses__() or importlib).
# •	Demonstrate open-closed principle — adding new features without modifying base 
# •	code.


# . Comprehensions (List, Dict, Set, Generator) (11–20)

# 11.	Use list comprehension to flatten a 2D list [[1, 2], [3, 4, 5], [6]] into [1, 2, 3, 4, 5, 6].

# 12.	Generate a list of all numbers from 1–100 that are divisible by 7 but not by 5 using comprehension.
res = [num for num in range(1,101) if num % 7 == 0 and num % 5 != 0]
print(res)

# 13.	Create a dictionary comprehension mapping numbers 1–10 to their cubes, but only include even numbers.
res = {num : num ** 3 for num in range(1, 11) if num %2 == 0}
print(res)

# 14.	Use set comprehension to extract all unique vowels from a given sentence.
sentenece = "Use set comprehension to extract all unique vowels from a given sentence"
res = {char for char in sentenece if char in ["a", "e", "i", "o", "u"]}
print(res)

# 15.	Write a nested comprehension to create a 3×3 matrix of numbers from 1–9.

# 16.	Use generator comprehension to lazily yield squares of numbers up to 10 and print them one by one.

# 17.	Given a dictionary of student names and scores, use comprehension to create a new dict with only students scoring above 80.
students = {"yash" : 84, "prasad":67, "mahesh":93, "kartik":86}
print({i[0] : i[1] for i in students.items() if i[1] > 80})

# 18.	Combine if–else logic inside a list comprehension to label numbers as "even" or "odd" from 1–10.
print(["Even" if num % 2==0 else "Odd"  for num in range(1, 11)])

# 19.	Build a set comprehension to find all words longer than 5 letters in a given paragraph (case-insensitive).
print({i.lower() for i in sentenece.split() if len(i) > 5})

# 20.	Use a dictionary comprehension to invert a dictionary (swap keys and values), handling potential duplicate values by storing them in lists.

# Advanced Python Functions — Set 2 (Recursion, Lambda & Decorators)

# 1.	Write a recursive function to calculate the sum of all digits of a number without using loops.
def sum_of_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_of_digits(n // 10)

print(sum_of_digits(1234))

# # 2.	Create a recursive function to find all permutations of a given string.
def permutations(s):
    if len(s) == 1:
        return [s]
    result = []
    for i in range(len(s)):
        for p in permutations(s[:i] + s[i+1:]):
            result.append(s[i] + p)
    return result

# Example
print(permutations("abc"))

# 3.	Write a lambda-based program that sorts a list of tuples based on the sum of tuple elements.
data = [(3, 5), (1, 2, 3), (4,), (2, 2, 2)]
sorted_data = sorted(data, key=lambda x: sum(x))
print(sorted_data)


# 4.	Create a decorator that logs the function name, input arguments, and return value each time it’s called.
def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with {args} {kwargs}")
        result = func(*args, **kwargs)
        print(f"{func.__name__} returned {result}")
        return result
    return wrapper

@logger
def add(a, b):
    return a + b

add(3, 4)

# 5.	Write a function that returns another function (closure) which remembers how many times it has been called.
def counter():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return count
    return inner

call = counter()
print(call())  # 1
print(call())  # 2
print(call())  # 3

# 6.	Create a recursive function to reverse a string without using slicing or built-in functions.
def reverse_string(s):
    if len(s) == 0:
        return ""
    return reverse_string(s[1:]) + s[0]

# Example
print(reverse_string("hello"))  # "olleh"

# 7.	Use a lambda expression with filter() to extract all words longer than 5 letters from a list of strings.
words = ["python", "is", "amazing", "and", "powerful"]
long_words = list(filter(lambda w: len(w) > 5, words))
print(long_words)


# 8.	Write a decorator factory that accepts a parameter (like n) and limits how many times a function can be called.
def limit_calls(n):
    def decorator(func):
        count = 0
        def wrapper(*args, **kwargs):
            nonlocal count
            if count < n:
                count += 1
                return func(*args, **kwargs)
            else:
                print("Function call limit reached!")
        return wrapper
    return decorator

@limit_calls(3)
def greet(name):
    print(f"Hello, {name}!")

greet("Yash")
greet("Manisha")
greet("Ravi")
greet("Extra")  # Limit reached


# 9.	Build a function that uses map() and lambda to convert a list of Celsius temperatures to Fahrenheit.
celsius = [0, 20, 37, 100]
fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))
print(fahrenheit)

# 10.	Implement a recursive function to generate the first n numbers of the Fibonacci sequence as a list.
def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    if n == 2:
        return [0, 1]
    seq = fibonacci(n - 1)
    seq.append(seq[-1] + seq[-2])
    return seq

print(fibonacci(10))

# A. Exception Handling (1–10)

# 1.	Write a program that handles multiple exceptions (ValueError, ZeroDivisionError, etc.) and prints a custom message for each.
try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    result = a / b
    print("Result:", result)

except ValueError:
    print("❌ Invalid input! Please enter numbers only.")
except ZeroDivisionError:
    print("❌ Cannot divide by zero.")
except Exception as e:
    print("⚠️ Unexpected error:", e)

# 2.	Create a function that reads a file — handle the case where the file doesn’t exist using a custom exception.
class FileMissingError(Exception):
    pass

def read_file(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        raise FileMissingError(f"File '{filename}' does not exist!")

try:
    content = read_file("data.txt")
    print(content)
except FileMissingError as e:
    print("❌", e)

# 3.	Define a custom exception class InvalidAgeError and raise it if the input age is less than 18.
class InvalidAgeError(Exception):
    def __init__(self, age):
        super().__init__(f"Invalid age: {age}. Must be at least 18.")

try:
    age = int(input("Enter your age: "))
    if age < 18:
        raise InvalidAgeError(age)
    print("✅ Age is valid.")
except InvalidAgeError as e:
    print(e)

# 4.	Demonstrate nested try–except–finally blocks with at least one re-raised exception.
try:
    try:
        x = int(input("Enter a number: "))
        y = int(input("Enter another number: "))
        print("Division:", x / y)
    except ZeroDivisionError:
        print("⚠️ Inner: Division by zero!")
        raise  # Re-raise the same exception
    finally:
        print("Inner finally: Always executed.")
except Exception as e:
    print("Outer except caught:", e)
finally:
    print("Outer finally block executed.")

# 5.	Implement a calculator that raises a custom exception if the user tries to divide by zero or enter non-numeric input.
class CalculatorError(Exception):
    pass

def calculator(a, b, op):
    try:
        if op == '+':
            return a + b
        elif op == '-':
            return a - b
        elif op == '*':
            return a * b
        elif op == '/':
            if b == 0:
                raise CalculatorError("Division by zero is not allowed.")
            return a / b
        else:
            raise CalculatorError("Invalid operator.")
    except TypeError:
        raise CalculatorError("Non-numeric input provided.")

try:
    print(calculator(10, 0, '/'))
except CalculatorError as e:
    print("❌ Calculator error:", e)

# 6.	Write a function that uses try...finally to ensure a database connection (mocked) is always closed, even if an exception occurs.
def connect_to_db():
    print("🔌 Connected to database.")
    return True

def close_db():
    print("❎ Database connection closed.")

def perform_db_operation():
    connection = connect_to_db()
    try:
        print("💾 Performing operation...")
        raise RuntimeError("Database operation failed!")
    finally:
        close_db()

try:
    perform_db_operation()
except RuntimeError as e:
    print("Error:", e)

# 7.	Demonstrate how to catch exceptions inside a list comprehension using a helper function.
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: /0"

nums = [(10, 2), (8, 0), (5, 5)]
results = [safe_divide(x, y) for x, y in nums]
print(results)
# Output: [5.0, 'Error: /0', 1.0]

# 8.	Create a function that logs all exceptions raised within it to a text file before re-raising them.
def risky_function():
    try:
        x = int("abc")  # Intentional error
    except Exception as e:
        with open("error_log.txt", "a") as log:
            log.write(f"Error: {type(e).__name__} - {e}\n")
        raise  # Re-raise after logging

try:
    risky_function()
except Exception as e:
    print("❗ Exception logged and re-raised:", e)

# 9.	Write a context manager class that suppresses only certain exception types (e.g., KeyError) but re-raises others.
class SuppressKeyError:
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is KeyError:
            print("⚠️ KeyError suppressed.")
            return True  # Suppress KeyError
        return False     # Re-raise others

data = {"name": "Yash"}
with SuppressKeyError():
    print(data["age"])  # KeyError suppressed

# 10.	Use raise ... from ... to chain exceptions and demonstrate how Python preserves the original traceback.
def divide_numbers(a, b):
    try:
        return a / b
    except ZeroDivisionError as e:
        raise ValueError("Invalid division attempt!") from e

try:
    divide_numbers(10, 0)
except Exception as e:
    print("⚙️ Exception chain preserved:")
    import traceback
    traceback.print_exc()
