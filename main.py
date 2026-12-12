import re

text = "Book: Python, Price: 250000"

result = re.search(r"Book: ([a-zA-Z]+), Price: (\d+)", text)

print(result.group(1))
print(result.group(2))