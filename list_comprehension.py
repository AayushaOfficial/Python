#1 to 100 in list
print("1 to 10: ",[x for x in range(1,11)])
print("1 to 10 squares", [x**2 for x in range(1,11)])
      
#dictionary comprehension
print("1 to 10 squares in dictionary: ",{x:x**2 for x in range(1,11)})

print({x:x**2 for x in range(1,11) if x%2==0}) #even squares
