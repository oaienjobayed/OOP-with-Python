#মূল ধারণা
#List comprehension হলো এক লাইনে নতুন তালিকা বানানোর সংক্ষিপ্ত পদ্ধতি।

#আগে for লুপ দিয়ে এভাবে লিখতে:
numbers = [1, 2, 3, 4]
result = []
for x in numbers:
    result.append(x * 2)
print(result)  # [2, 4, 6, 8]

#List comprehension দিয়ে একই কাজ:
numbers = [1, 2, 3, 4]
result = [x * 2 for x in numbers]
print(result)  # [2, 4, 6, 8]

#শর্ত যোগ করা (filter-এর মতো)
#শেষে if বসালে শুধু শর্ত মেলা আইটেম নেওয়া হয়:
numbers = [1, 2, 3, 4, 5, 6]

evens = [x for x in numbers if x % 2 == 0]
print(evens)  # [2, 4, 6]

#দুটো একসঙ্গে
#বদলানো আর বাছা একসাথে করা যায়। যেমন জোড় সংখ্যাগুলোর বর্গ:
numbers = [1, 2, 3, 4, 5, 6]

result = [x ** 2 for x in numbers if x % 2 == 0]
print(result)  # [4, 16, 36]

"""""
map/filter-এর সঙ্গে তুলনা
একই কাজ তিন ভাবে, জোড় সংখ্যার বর্গ:
ফলাফল এক, কিন্তু list comprehension পড়তে অনেক সহজ। তাই বাস্তবে পাইথনে বেশিরভাগ সময় এটাই ব্যবহার করা হয়।
"""""
numbers = [1, 2, 3, 4, 5, 6]

# map + filter + lambda
r1 = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers)))

# list comprehension
r2 = [x ** 2 for x in numbers if x % 2 == 0]

print(r1)  # [4, 16, 36]
print(r2)  # [4, 16, 36]
