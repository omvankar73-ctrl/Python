"""t1=(100,20,"hello","world",10.20,30.50)
print(t1.count(100))
print(t1.index("hello"))"""

#tuple to list
t1=(100,20,"hello","world",10.20,30.50)
l1=list(t1)
l1.append("python")
t1=tuple(l1)
print(t1)