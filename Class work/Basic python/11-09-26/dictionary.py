"""dic={1: "apple", 2: "banana", 3: "cherry"}
print(dic)
print(dic.get(2))#use get method to get the value of key 2
print(dic.items())#use items method to get the key-value pairs
print(dic.keys())#use keys method to get the keys
print(dic.values())#use values method to get the values
dic.pop(2)#use pop method to remove the key-value pair with key 2
dic.update({4: "date"})#use update method to add a new key-value pair
dic.clear()#use clear method to remove all key-value pairs
dic.copy()#use copy method to create a copy of the dictionary
dic.popitem()#use popitem method to remove the last key-value pair"""

#tuple to dictionary
t=(1,2,3) 
d1={}
print(d1.fromkeys(t,"20"))#use fromkeys method to create a dictionary from the tuple with a default value
l=[1,2,3]
l1=[53,24,56]
d={l:l1}
print(d)