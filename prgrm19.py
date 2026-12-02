string=input("Enter a string:")
seen=""
for ch in seen:
    if ch not in seen:
        print(ch,":",string.count(ch))
        seen += ch
