""""
Recursion-এর দুটো অংশ
প্রতিটা recursive ফাংশনে এই দুটো অংশ থাকতেই হবে:
অংশ	                 কাজ
Base case	      কখন থামবে, সেটা বলে দেয়
Recursive case	  ফাংশন নিজেকে ছোট একটা সমস্যা দিয়ে ডাকে
Base case না থাকলে ফাংশন কখনো থামবে না, আর পাইথন শেষে error দেবে।
"""
#উদাহরণ: ১ থেকে n পর্যন্ত যোগফল
def sum_to(n):
    if n == 0:          # base case
        return 0
    return n + sum_to(n - 1)   # recursive case

print(sum_to(4))  # 10


#আরেকটা উদাহরণ: factorial
#factorial মানে ৫ × ৪ × ৩ × ২ × ১ = ১২০। লক্ষ করো, 5! = 5 × 4!, অর্থাৎ বড় সমস্যাটা একই ধরনের ছোট সমস্যায় ভাঙছে।
def factorial(n):
    if n == 0:                      # base case
        return 1
    return n * factorial(n - 1)     # recursive case

print(factorial(5))  # 120
"""
Fibonacci
Fibonacci সংখ্যামালা হলো এমন একটা ক্রম, যেখানে প্রতিটা সংখ্যা তার আগের দুটো সংখ্যার যোগফল:
0, 1, 1, 2, 3, 5, 8, 13, 21, ...
"""
def fib(n):
    if n == 0:                          # base case ১
        return 0
    if n == 1:                          # base case ২
        return 1
    return fib(n - 1) + fib(n - 2)      # recursive case

print(fib(6))  # 8

"""
প্রশ্ন: পুরো Project-এর মোট সাইজ কত?
for লুপ দিয়ে এটা কঠিন, কারণ কয় স্তর গভীর সেটা জানা নেই। কিন্তু recursion-এ খুব সহজ, কারণ সমস্যাটা নিজের ছোট রূপে ভাঙে:
একটা ফোল্ডারের সাইজ = তার ফাইলগুলোর সাইজ + ভেতরের প্রতিটা ফোল্ডারের সাইজ
"ভেতরের ফোল্ডারের সাইজ" বের করাটা আবার একই সমস্যা। এটাই recursion।
কোড
ফোল্ডারকে আমরা পাইথনের dictionary দিয়ে বোঝাব। ফাইলের মান একটা সংখ্যা (সাইজ), আর ফোল্ডারের মান আরেকটা dictionary:
"""
project = {
    "notes.txt": 10,
    "photos": {
        "a.jpg": 200,
        "b.jpg": 300,
        "old": {
            "c.jpg": 100
        }
    },
    "code": {
        "main.py": 5
    }
}

def folder_size(folder):
    total = 0
    for name, item in folder.items():
        if isinstance(item, dict):          # এটা ফোল্ডার
            total += folder_size(item)      # recursive case
        else:                               # এটা ফাইল (base case)
            total += item
    return total

print(folder_size(project))  # 615

#আরেকটা ছোট বাস্তব উদাহরণ: নেস্টেড তালিকা সমতল করা
data = [1, [2, 3], [4, [5, 6]], 7]

def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result += flatten(item)     # তালিকার ভেতরে তালিকা, আবার ডাকো
        else:
            result.append(item)         # সাধারণ সংখ্যা, সরাসরি নাও
    return result

print(flatten(data))  # [1, 2, 3, 4, 5, 6, 7]