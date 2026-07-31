with open("demo.txt") as f:
    data=f.read()

with open("copy.txt","w") as c:
    c.write(data)