keywords = ["python", "machine learning", "sql", "java"]

resume = input("Paste Resume Text: ").lower()

found = []

for keyword in keywords:
    if keyword in resume:
        found.append(keyword)

print("Keywords Found:")
for item in found:
    print("-", item)
