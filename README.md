# Problem Solving

## Week 1

### 1. Contains Duplicate

**Difficulty:** Easy  
**Language:** Java

**Problem:** https://leetcode.com/problems/contains-duplicate/

**Approach 1: Brute Force**
- Used nested loops to compare elements.
- Time Complexity: O(n²)
- Space Complexity: O(1)
- Result: Time Limit Exceeded.

**Approach 2: HashSet**
- Used a HashSet to track previously seen numbers.
- Time Complexity: O(n).
- Space Complexity: O(n).
- Result: Accepted.

**What I learned:**
- How to detect duplicates in an array.
- How to use HashSet in Java.
- The difference between brute force and optimized solutions.
- How time complexity affects performance.

### 2. Two Sum

**Difficulty:** Easy  
**Language:** Java

**Problem:** https://leetcode.com/problems/two-sum/

**Approach 1: Brute Force**
- Used nested loops to find two numbers that add up to the target.
- Time Complexity: O(n²)
- Space Complexity: O(1)

**Approach 2: HashMap**
- Used a HashMap to store numbers and their indices.
- Time Complexity: O(n).
- Space Complexity: O(n).

**What I learned:**
- How to use HashMap in Java.
- How to find two numbers that add up to a target.
- How to improve a solution using HashMap.

### 3. Valid Palindrome

**Difficulty:** Easy  
**Language:** Java

**Problem:** https://leetcode.com/problems/valid-palindrome/

**Approach 1: String Cleaning**
- Removed spaces and special characters.
- Converted the string to lowercase.
- Compared characters from both ends.
- Time Complexity: O(n²).
- Space Complexity: O(n).
- Result: Accepted.

**Approach 2: Two Pointers**
- Used two pointers (`left` and `right`) starting from opposite ends of the string.
- Skipped non-alphanumeric characters using `Character.isLetterOrDigit()`.
- Compared characters ignoring case using `Character.toLowerCase()`.
- Moved both pointers toward the center without creating a new string.
- Time Complexity: O(n).
- Space Complexity: O(1).
- Result: Accepted.

**What I learned:**
- How to check if a string is a palindrome.
- How string concatenation affects performance.
- How to use the Two Pointers technique.
- Why nested loops do not always mean O(n²) time complexity.
- How to optimize space complexity from O(n) to O(1).


## Week 2

### 1. Binary Search

**Difficulty:** Easy  
**Language:** Java

**Problem:** https://leetcode.com/problems/binary-search/

**Approach: Binary Search**
- Used two pointers (`low` and `high`) to define the search range.
- Calculated the middle index (`mid`) in each iteration.
- Compared the middle element with the target.
- Eliminated half of the search range based on the comparison.
- Returned the target's index if found, or `-1` if not found.
- Time Complexity: O(log n).
- Space Complexity: O(1).
- Result: Accepted.

**What I learned:**
- How Binary Search works on a sorted array.
- How to use `low`, `high`, and `mid` to find a target.
- How to update the search boundaries correctly.
- Why Binary Search has O(log n) time complexity.

### 2. Valid Anagram

**Difficulty:** Easy  
**Language:** Java

**Problem:** https://leetcode.com/problems/valid-anagram/

**Approach 1: Brute Force**
- Used nested loops to find matching characters.
- Used a boolean array to track already matched characters.
- Time Complexity: O(n²).
- Space Complexity: O(n).
- Result: Time Limit Exceeded.

**Approach 2: Frequency Counting**
- Used an integer array of size 26 to count character frequencies.
- Incremented the count for each character in the first string.
- Decremented the count for each character in the second string.
- Checked that all frequencies were zero.
- Time Complexity: O(n).
- Space Complexity: O(1).
- Result: Accepted.

**What I learned:**
- How to check whether two strings are anagrams.
- How to use a frequency array to count character occurrences.
- How to convert lowercase letters into array indices.
- How to optimize time complexity from O(n²) to O(n).

### 3. Best Time to Buy and Sell Stock

**Difficulty:** Easy  
**Language:** Java

**Problem:** https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

**Approach 1: Brute Force**
- Used nested loops to check every possible buying and selling pair.
- Ensured the selling day comes after the buying day.
- Calculated the profit for each pair and tracked the maximum profit.
- Time Complexity: O(n²).
- Space Complexity: O(1).
- Result: Time Limit Exceeded.

**Approach 2: One Pass (Greedy)**
- Traversed the array once.
- Kept track of the minimum stock price seen so far.
- Calculated the potential profit for each selling day.
- Updated the maximum profit whenever a higher profit was found.
- Time Complexity: O(n).
- Space Complexity: O(1).
- Result: Accepted.

### 4. Valid Parentheses

**Difficulty:** Easy  
**Language:** Java  
**Problem:** https://leetcode.com/problems/valid-parentheses/

**Approach: Stack (LIFO)**

- Used a stack to store opening brackets: `(`, `{`, and `[`.
- Traversed the string character by character.
- When encountering a closing bracket, checked whether the stack was empty.
- Used `peek()` to compare the closing bracket with the most recent opening bracket.
- Used `pop()` to remove matching opening brackets.
- Returned `false` immediately if the brackets did not match.
- After processing the entire string, returned `stack.isEmpty()` to ensure all brackets were matched.

**Time Complexity:** O(n)  
**Space Complexity:** O(n)  
**Result:** Accepted


## Week 3

### 1. Running Sum of 1D Array

**Difficulty:** Easy  
**Language:** Python 3

**Problem:** https://leetcode.com/problems/running-sum-of-1d-array/

**Approach: Prefix Sum**
- Created an empty list to store the running sums.
- Initialized a variable `total` to zero.
- Used a `for` loop to iterate through the numbers.
- Added each number to `total`.
- Used `append()` to store each running sum in the new list.
- Returned the final list.

**Time Complexity:** O(n)  
**Space Complexity:** O(n)  
**Result:** Accepted.

**What I learned:**
- How to use `for` loops in Python.
- How to work with lists and `append()`.
- How to calculate a running sum.


### 2. Design Parking System

**Difficulty:** Easy  
**Language:** Python 3

**Problem:** https://leetcode.com/problems/design-parking-system/

**Approach: Object-Oriented Programming (OOP)**
- Created a `ParkingSystem` class to manage three types of parking spaces.
- Used `__init__` to initialize the number of available big, medium, and small parking spaces.
- Used `self` to store and access instance attributes.
- Implemented the `addCar()` method to check the car type and available parking spaces.
- Decreased the corresponding parking space count when a car successfully parks.
- Returned `True` if a parking space was available, otherwise returned `False`.
- Used conditional statements (`if` and `elif`) to handle different car types.

**Time Complexity:** O(1)  
**Space Complexity:** O(1)  
**Result:** Accepted.

### 3. Design an Ordered Stream

**Difficulty:** Easy  
**Language:** Python 3

**Problem:** https://leetcode.com/problems/design-an-ordered-stream/

**Approach: Array + Pointer**
- Created a list of size `n` initialized with empty strings to store incoming values.
- Used `idKey - 1` to map the problem's 1-based IDs to Python's 0-based list indices.
- Initialized a pointer `ptr` to 1 to track the next expected ID.
- Used the `insert()` method to place each incoming value at its corresponding position.
- Created an empty list `chunk` to collect consecutive available values.
- Used a `while` loop to collect values starting from the current pointer until reaching an empty position or the end of the array.
- Used `append()` to add each available value to `chunk`.
- Incremented `ptr` after processing each value to maintain the correct order.
- Returned `chunk` after the loop.

**Time Complexity:**
- Constructor: O(n).
- Insert (worst case): O(n).
- Amortized processing time per insertion: O(1).

**Space Complexity:** O(n).

**Result:** Accepted.


### 4. Merge Two Sorted Lists

**Difficulty:** Easy  
**Language:** Python 3

**Problem:** https://leetcode.com/problems/merge-two-sorted-lists/

**Approach: Two Pointers + Dummy Node**
- Created a dummy node using `ListNode(0)` to simplify building the merged linked list.
- Initialized a pointer `tail` to track the last selected node.
- Used a `while` loop to iterate while both linked lists were non-empty.
- Compared the current node values using `list1.val` and `list2.val`.
- Connected the node with the smaller value to `tail.next`.
- Advanced the corresponding list pointer to the next node.
- Updated `tail` after connecting each node.
- Attached the remaining nodes when one of the lists became empty.
- Returned `dummy.next` as the head of the merged linked list.
- Reused existing nodes instead of creating a new linked list from scratch.

**Time Complexity:** O(n + m)  
**Space Complexity:** O(1)  
**Result:** Accepted.


### 5. Reverse Linked List

**Difficulty:** Easy  
**Language:** Python 3

**Problem:** https://leetcode.com/problems/reverse-linked-list/

**Approach: Iterative (Three Pointers)**
- Initialized `prev` to `None` and `curr` to `head`.
- Used a `while` loop to traverse the linked list.
- Used `nextNode` to temporarily store the reference to the next node.
- Reversed the current node's connection using `curr.next = prev`.
- Moved `prev` forward to the current node.
- Moved `curr` forward using the saved `nextNode` reference.
- Repeated the process until `curr` became `None`.
- Returned `prev` as the new head of the reversed linked list.
- Reversed the linked list in place without creating new nodes.

**Time Complexity:** O(n)  
**Space Complexity:** O(1) 
**Result:** Accepted.

