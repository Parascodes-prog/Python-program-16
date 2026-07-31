lst=[1,2,2,3,1,2]

d={}

for i in lst:
    d[i]=d.get(i,0)+1

print(d)