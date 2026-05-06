numbers1=[10,20,30,40]
numbers2=[1,2,3,4]

result=map(lambda x, y:x+y, numbers1, numbers2)

print("Addition of two lists")
print(list(result))

nums=[2,4,6,8]
doubled=list(map(lambda n: n*2, nums))
print("The doubled list is ", doubled)

def sq(n):
    return n*n

square=list(map(sq, nums))

print("Square of numbers in the list ")
print(square)