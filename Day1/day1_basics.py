'''
📝 Day 1 Practice Questions
"""
# 🔹 Section 1: Functions & Loops
'''
"""
1. Write a function is_prime(n) that checks if a number is prime.
2. Write a function that takes a number n and prints the multiplication table up to n.
3. Write a function reverse_string(s) that reverses a string without using slicing ([::-1]).
4. Using a loop, calculate the factorial of a number without recursion.
5. Write a function that generates the first n numbers of the Fibonacci sequence.

# 1. Write a function is_prime(n) that checks if a number is prime.
def is_prime(number):
    count=0
    if(number<=1):
        return "not_prime"

    for i in range(1,number+1):
        if(number%i==0):
            count+=1
    if(count>2):
        return "not_prime"
    else:
        return "prime"
print(is_prime(45))

# 2. Write a function that takes a number n and prints the multiplication table up to n.
def printTable(n):
    table=[]
    for i in range(1,11):
        table.append(n*i)
    return table

print(printTable(2))

        
# 3. Write a function reverse_string(s) that reverses a string without using slicing ([::-1]).
def reverse_string(s):
    rev_str=""
    for i in range(len(s)-1,-1,-1):
        rev_str+=s[i]
    return rev_str
    
print(reverse_string("Aditya"))

# 4. Using a loop, calculate the factorial of a number without recursion.
def find_factorial(n):
    result=1
    for i in range(1,n+1):
        result*=i
    return result
print(find_factorial(5))

# 5. Write a function that generates the first n numbers of the Fibonacci sequence.
def find_fibonacci(n):
    fibolist=[]
    curr=1
    prev=0
    if(n==1):
        fibolist.append(0)
        return fibolist
    if(n==0):
        return fibolist
     
    fibolist.append(0)
    fibolist.append(1)
    while len(fibolist)<=n-1:
        fibolist.append(fibolist[curr]+fibolist[prev])
        prev+=1
        curr+=1
    return fibolist

print(find_fibonacci(3))"""

"""
🔹 Section 2: Data Structures & Conditionals"""

"""

1. Given a list of numbers, write a program to remove duplicates without using set().
2. Write a program that counts the frequency of each character in a string and stores it in a dictionary.
3. Given a dictionary of students and their marks, write a program to print the student with the highest marks.
4. Write a program that checks if a given string is a palindrome.
5. Implement a simple grading system: 90+ → A, 80–89 → B, 70–79 → C, below 70 → Fail.


def removeDuplicate(list):
    if(len(list))<1:
        return "List is empty."
    result=[]
    for i in range(0,len(list)):
        if(list[i] not in result):
            result.append(list[i])
    return result
print(removeDuplicate([1,2,3,2,4,1,5]))
        
# 2. Write a program that counts the frequency of each character in a string and stores it in a dictionary.

def charFrequency(str):
    result={}
    count=0
    for i in range(0,len(str)):
        for j in range(0,len(str)):
            if(str[i]==str[j]):
                count+=1
        result.update({str[i]:count})
        count=0
    return result
print(charFrequency("Chhapra"))

# 3. Given a dictionary of students and their marks, write a program to print the student with the highest marks.

def getMaxValue(details):
    if(len(details)<=0):
        return "Please provide student details."
    valuesList=list(details.values())
    max=valuesList[0]
    for i in range(1,len(valuesList)):
        if(valuesList[i]>max):
            max=valuesList[i]
    return max
            
student_marks = {
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78,
    "David": 95,
    "Eve": 88
}
print(getMaxValue(student_marks))

# 4. Write a program that checks if a given string is a palindrome.

def isPalindrome(str):
    if(str.lower()==str[::-1].lower()):
        return True
    else: return False
print(isPalindrome("Malam"))

# 5. Implement a simple grading system: 90+ → A, 80-89 → B, 70-79 → C, below 70 → Fail.
def findGrade(marks):
    if(marks>=90):
        return "A"
    elif(marks>=80 and marks<=89):
        return "B"
    elif(marks>=70 and marks<=79):
        return "C"
    elif(marks<70):
        return "Fail"
    else: return "Invalid Input!"

print(findGrade(79))

"""
'''🔹 Section 3: OOP (Classes & Objects)'''
"""
1. Create a class BankAccount with attributes owner and balance. Add methods: deposit(amount), withdraw(amount) (prevent overdraft).
2. Create a Rectangle class with methods to calculate area and perimeter.
3. Extend the Car class into ElectricCar with an extra attribute battery_capacity.
4. Write a class Student that stores name and marks in 3 subjects. Add a method to calculate average marks.
5. Implement a Book class with title, author, and pages attributes. Add a method is_long() that returns True if the book has more than 300 pages."""

# 1. Create a class BankAccount with attributes owner and balance. Add methods: deposit(amount), withdraw(amount) (prevent overdraft).
"""class BankAccount:
    def __init__(self,owner,balance):
        self.owner=owner
        if(balance<0):
            raise ValueError("\tError! Invalid Balance")
        self.balance=balance
    def deposit(self,amount):
        if(amount<1):
            return "\tError! amount should be more than 0"
        self.balance+=amount
        return "Success"
    def withdraw(self,amount):
        if(amount<1 or amount>self.balance):
            return "\tError! amount must be grater than 0 and less than your available balance"
        self.balance=self.balance-amount
        return "Success"

    
# 2. Create a Rectangle class with methods to calculate area and perimeter.
class Reactanle:
    def __init__(self,length,breadth):
        if(breadth<0 or length<0):
            raise ValueError("\tError! Invalid dimension")
        self.length=length
        self.breadth=breadth
    def findArea(self):
        return self.length*self.breadth
    def findPerimeter(self):
        return (2*(self.length+self.breadth))


# 3. Extend the Car class into ElectricCar with an extra attribute battery_capacity.
class Car:
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
class ElectricCar(Car):
    def __init__(self,brand,model,battery_capacity):
        super().__init__(brand,model)
        self.battery_capacity=battery_capacity

# 4. Write a class Student that stores name and marks in 3 subjects. Add a method to calculate average marks.
class Student:
    def __init__(self,name,historyMark,geoMarks,bioMarks):
        self.name=name
        self.historyMark=historyMark
        self.geoMark=geoMarks
        self.bioMarks=bioMarks
    def getAverageMarks(self):
        return ((self.historyMark+self.bioMarks+self.geoMark)/3)

    
# 5. Implement a Book class with title, author, and pages attributes. Add a method is_long() that returns True if the book has more than 300 pages.
class Book:
    def __init__(self,title,author,pages):
        self.title=title
        self.author=author
        self.pages=pages
    def is_long(self):
        if(self.pages>300):
            return True
        else:return False
"""        

    
    
    
    
"""🔹 Section 4: File Handling & Error Handling

1. Write a program that reads a text file and prints the number of words in it.
2. Write a program that copies the contents of one file to another.
3. Create a program that appends user input to a file (without overwriting existing content).
4. Write a program that handles ZeroDivisionError (e.g., dividing numbers safely).
5. Write a program that opens a file, but if the file doesn’t exist, it creates a new one instead of crashing.
"""
# 1. Write a program that reads a text file and prints the number of words in it.

'''def wordCount(filename):
    f=open(filename,"r")
    content=f.read()
    f.close()
    count=0
    for i in range(0,len(content)):
        if(content[i]==" "):
            count+=1
    return count+1 # one for last word after which there is no any space.
print(wordCount("file.txt"))

# 2. Write a program that copies the contents of one file to another.

def copy(file_source, file_destination):
    fs=open(file_source,"r")
    fd=open(file_destination,"w")
    content=fs.read()
    fd.write(content)
    fs.close()
    fd.close()
    return "File copied successfully."
copy("file.txt","copyfile.txt")

    
# 3. Create a program that appends user input to a file (without overwriting existing content).
def userInputs():
    input_data=input("Enter your input : ")
    f=open("input_file.txt","a")
    f.write(input_data)
    f.close()
userInputs()

# 4. Write a program that handles ZeroDivisionError (e.g., dividing numbers safely).
try:
    num1 = int(input("Enter a numerator: "))
    num2 = int(input("Enter a denominator: "))
    result = num1 / num2
    print(f"The result is: {result}")
except ValueError:
    print("Invalid input: Please enter integers only.")
except ZeroDivisionError:
    print("Error: Cannot divide by zero.")
except Exception as e:  # Catch-all for other exceptions
    print(f"An unexpected error occurred: {e}")
else:
    print("Division successful!")
finally:
    print("Execution complete.")
    
# 5. Write a program that opens a file, but if the file doesn’t exist, it creates a new one instead of crashing.
def open_file():
   try:
        f=open("temp_file.txt","a")
        f.write("nothing")
        f.close()
   except IOError:
       print(IOError)
open_file()
'''

