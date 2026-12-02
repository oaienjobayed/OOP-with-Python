#১. random: এলোমেলো সংখ্যা ও বাছাই
import random

print(random.randint(1, 6))                      # ১ থেকে ৬ (দুই প্রান্তসহ)
print(random.choice(["Ali", "Sam", "Zubayer"]))  # একটা বাছাই

names = ["Ali", "Sam", "Zubayer", "Rahim"]
random.shuffle(names)                            # তালিকাটাই এলোমেলো হয়
print(random.sample(names, 2))                   # ২ জন বাছাই, কেউ দুবার আসবে না
#কোথায় লাগে: OTP বানানো, গেম, লাকি ড্র, টেস্টের জন্য নকল ডেটা।

#২. datetime: তারিখ ও সময়
"""""
strftime = তারিখ থেকে স্ট্রিং (সাজিয়ে দেখানো)
strptime = স্ট্রিং থেকে তারিখ (পড়া)
%d দিন, %m মাস, %Y সাল
"""""
from datetime import datetime, date, timedelta

d1 = datetime(2026, 12, 2)
d2 = d1 + timedelta(days=10)          # ১০ দিন পরের তারিখ
print(d2.strftime("%d-%m-%Y"))        # 12-12-2026

# স্ট্রিং থেকে তারিখ বানানো
d3 = datetime.strptime("25-12-2026", "%d-%m-%Y")

# দুই তারিখের ব্যবধান
diff = date(2026, 12, 25) - date(2026, 12, 2)
print(diff.days)                      # 23
#কোথায় লাগে: অর্ডারের সময় রাখা, বয়স হিসাব, ডেডলাইনের কত দিন বাকি, লগ ফাইলে সময়।

#৩. json: JSON ডেটা পড়া ও লেখা
#JSON হলো ডেটা আদান-প্রদানের সবচেয়ে চলিত ফরম্যাট, দেখতে অনেকটা পাইথনের dictionary-র মতো।
"""""
মনে রাখার উপায়: শেষে s (string) থাকলে স্ট্রিংয়ের সঙ্গে কাজ (dumps, loads), s না থাকলে ফাইলের সঙ্গে (dump, load)।
বাংলা লেখা থাকলে json.dumps(data, ensure_ascii=False) দিলে বাংলা অক্ষর ঠিকমতো থাকে।
dictionary  ──dumps──▶  স্ট্রিং (লেখা)  ──পাঠাও/সেভ করো──▶  ...
dictionary  ◀──loads──  স্ট্রিং (লেখা)  ◀──গ্রহণ করো──────  ...
"""""
import json

data = {"name": "Rahim", "marks": 85}

text = json.dumps(data)               # dictionary → JSON স্ট্রিং
print(text)                           # {"name": "Rahim", "marks": 85}

back = json.loads(text)               # JSON স্ট্রিং → dictionary
print(back["name"])                   # Rahim

# ফাইলে লেখা ও পড়া
with open("data.json", "w") as f:
    json.dump(data, f)

with open("data.json") as f:
    loaded = json.load(f)
#কোথায় লাগে: API-র ডেটা, কনফিগ ফাইল, ছোট প্রজেক্টে ডেটা সংরক্ষণ। আগে আমরা যে nested dictionary ঘেঁটেছি, বাস্তবে JSON ঠিক সেরকম দেখতেই হয়।

#৪. os: ফাইল ও ফোল্ডার নিয়ে কাজ
import os

print(os.getcwd())                       # এখন কোন ফোল্ডারে আছি
print(os.listdir("."))                   # ফোল্ডারের ভেতরের নামের তালিকা

path = os.path.join("data", "notes.txt") # পাথ জোড়া লাগানো (data/notes.txt)
print(os.path.exists(path))              # ফাইলটা আছে কি? True/False

os.makedirs("output", exist_ok=True)     # ফোল্ডার বানানো

#আর os.walk দিয়ে ফোল্ডারের ভেতরের সব স্তর ঘোরা যায়:
for folder, subfolders, files in os.walk("Project"):
    for f in files:
        print(os.path.join(folder, f))
#কোথায় লাগে: সব .csv ফাইল খোঁজা, ফোল্ডার বানানো, ফাইলের সাইজ দেখা, ফাইল সাজানো।