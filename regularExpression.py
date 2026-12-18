import re
text="My contact number is 9324563278"
result=re.findall(r'\d+',text)
print(result)

# Basic charachter matching
text="Python is powerful"
print(re.findall("Python",text))
print(re.findall("power",text))

# understanding repetition operators
text= "a aa aaa aaaa b ab abb"
print(re.findall(r'a*',text))
print(re.findall(r'a+',text))
print(re.findall(r'a?',text))

# character class
text="Python123 Java456 c++"
print(re.findall(r'[A-Z]',text))
print(re.findall(r'[0-9]',text))
print(re.findall(r'[A-Za-z]',text))

# grouping and alteration
text="I like python and Java"
pattern=r"python|Java|z"
print(re.findall(pattern,text))

# grouping example
text="2025-12-16"
pattern=r"(\d{4}-(\d{2})-(\d{2}))"
result=re.search(pattern, text)

if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))


# common practices and techniques
# technique 1: Word boundaries
text= "cat category scatter cat"
print(re.findall(r'\bcat\b',text))

# Technique 2: Greedy and non-greedy matching
text="<p>Hello<p/><p>World</p>"
print(re.findall(r'<.*>',text))
print(re.findall(r'<.?>',text))

# Technique 3: Case-insensitive matching
text="Python PYTHON python"
print(re.findall(r'python',text,re.IGNORECASE))

text="Python is easy and powerful"
# search
print(re.search(r'Python',text))
# finad all
print(re.findall(r'python',text))
# replace
print(re.sub(r'Python','Java',text))
# split
print(re.split(r'\s+',text))

text="100 USD, 200 INR, 300 USD"
pattern=r"\d+(?!USD)"
print(re.findall(pattern, text))

