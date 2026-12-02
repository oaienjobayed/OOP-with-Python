#৫. collections: বিশেষ ধরনের ডেটা কাঠামো
#ক) Counter: গোনা
from collections import Counter

c = Counter("banana")
print(c)                      # Counter({'a': 3, 'n': 2, 'b': 1})
print(c.most_common(1))       # [('a', 3)]

words = ["apple", "ball", "apple", "cat", "apple"]
print(Counter(words)["apple"])   # 3

#খ) defaultdict: গ্রুপ করা (key না থাকলে নিজে বানিয়ে নেয়)
from collections import defaultdict

groups = defaultdict(list)
for name, dept in [("Rahim", "CSE"), ("Karim", "EEE"), ("Salma", "CSE")]:
    groups[dept].append(name)

print(dict(groups))   # {'CSE': ['Rahim', 'Salma'], 'EEE': ['Karim']}
#সাধারণ dictionary-তে না-থাকা key-তে append করলে error আসত, defaultdict-এ আসে না।

#গ) deque: দুই মাথা থেকেই দ্রুত ঢোকানো/বের করা
from collections import deque

q = deque([1, 2, 3])
q.append(4)           # ডানে যোগ
q.appendleft(0)       # বাঁয়ে যোগ
print(q.popleft())    # 0  (বাঁ থেকে বের)
print(q)              # deque([1, 2, 3, 4])
"""""
কোথায় লাগে: 
Counter: শব্দ গোনা, ভোট গোনা, সবচেয়ে বেশি আসা জিনিস
defaultdict: বিভাগ অনুযায়ী গ্রুপ করা
deque: লাইন বা queue বানানো (DSA-তে খুব কাজে লাগবে)
"""""

#৬. itertools: লুপের বিশেষ কৌশল
from itertools import combinations, permutations, product, chain

# combinations: বাছাই, ক্রম গুরুত্বহীন
print(list(combinations([1, 2, 3], 2)))
# [(1, 2), (1, 3), (2, 3)]

# permutations: সাজানো, ক্রম গুরুত্বপূর্ণ
print(list(permutations([1, 2, 3], 2)))
# [(1, 2), (1, 3), (2, 1), (2, 3), (3, 1), (3, 2)]

# product: সব জোড়ার মিশ্রণ
print(list(product("AB", [1, 2])))
# [('A', 1), ('A', 2), ('B', 1), ('B', 2)]

# chain: কয়েকটা তালিকা জোড়া লাগানো
print(list(chain([1, 2], [3, 4])))
# [1, 2, 3, 4]
#কোথায় লাগে: সব সম্ভাব্য সমন্বয় বের করা, টেস্ট কেসের মিশ্রণ বানানো, একাধিক তালিকা একসঙ্গে ঘোরা, DSA-র সমস্যা।
