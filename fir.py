with open("numbers.txt","w",encoding="utf-8") as f:
    f.write("""10
25
    
hello
40
15
abc
30""")
print("written")
numbers=[]
with open("numbers.txt","r",encoding="utf-8") as f:
        text=f.readlines()
        print(text)
for line in text:
        line=line.strip()
        print(line)
        if line == "":
            continue
        try:
           numbers.append(int(line))
        except ValueError:
             continue
print(numbers)
total=sum(numbers)
avg=total/len(numbers)
print("AVERAGE",avg)
print("largest",max(numbers))
print("smallest",min(numbers))

