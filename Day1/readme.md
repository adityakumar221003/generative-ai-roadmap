# 📝 Day 1 – Python Foundations

This folder contains all my **Day 1 practice code** from the roadmap.  
The focus was on **Python basics (functions, loops, OOP, file handling, and error handling)**.  

---

## 📌 Topics Covered

### 🔹 Section 1: Functions & Loops
- Prime number check (`is_prime`)  
- Multiplication table generator (`printTable`)  
- String reversal without slicing (`reverse_string`)  
- Factorial calculation using loops (`find_factorial`)  
- Fibonacci sequence generator (`find_fibonacci`)  

---

### 🔹 Section 2: Data Structures & Conditionals
- Remove duplicates from a list (without `set`)  
- Character frequency counter in a string (`charFrequency`)  
- Find student with highest marks from a dictionary (`getMaxValue`)  
- Palindrome check (`isPalindrome`)  
- Simple grading system (`findGrade`)  

---

### 🔹 Section 3: OOP (Classes & Objects)
- **BankAccount** class (deposit, withdraw with overdraft prevention)  
- **Rectangle** class (area & perimeter)  
- **Car → ElectricCar** inheritance (extra `battery_capacity`)  
- **Student** class (average marks calculation)  
- **Book** class (`is_long` check for >300 pages)  

---

### 🔹 Section 4: File Handling & Error Handling
- Count words in a text file (`wordCount`)  
- Copy file contents (`copy`)  
- Append user input to a file (`userInputs`)  
- Safe division with `ZeroDivisionError` handling  
- Open or create a file if not found (`open_file`)  

---

## ✅ Output Preview
Some sample outputs from the code:
```bash
print(is_prime(45))  # not_prime
print(printTable(2)) # [2, 4, 6, ..., 20]
print(reverse_string("Aditya")) # aytidA
print(find_factorial(5)) # 120
print(find_fibonacci(3)) # [0, 1, 1]

print(removeDuplicate([1,2,3,2,4,1,5])) # [1,2,3,4,5]
print(charFrequency("Chhapra")) # {'C':1, 'h':2, 'a':2, 'p':1, 'r':1}
print(getMaxValue(student_marks)) # 95
print(isPalindrome("Malam")) # True
print(findGrade(79)) # C
