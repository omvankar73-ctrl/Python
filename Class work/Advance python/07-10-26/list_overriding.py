class reverse:
    def fun(self):
        numbers = [10, 20, 30, 40, 50]
        rev = []
        for i in range(len(numbers) - 1, -1, -1):
         rev.append(numbers[i])
        print("Original List:", numbers)
        print("Reversed List:", rev)
class dic:
   def fun(self):
      l=[32,41,16]
      l1=[65,54,21]
      ans={}
      for i in range(len(l)):
         ans[l[i]]= l1[i]
      super().fun()
      print("dictionary is ",ans)
class dup(dic,reverse):
   def fun(self):
      l=[1,2,3,1,2]
      ans=[]
      for value in l:
         if value not in ans:
            ans.append(value)
      super().fun()
      print(ans)
obj=dup()
obj.fun()
