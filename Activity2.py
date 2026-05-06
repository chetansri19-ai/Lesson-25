s1={10,20,30}
s2={1,2,3}

s3=list(zip(s1,s2))

print(s3)
print()

list1=[5,10,15,20]
list2=[1,2,3,4]

for x,y in zip(list1,list2[::-1]):
    print(x,y)


stocks=["AAPL","GOOGL","TSLA","AMZN"]
prices=[180,140,220,125]

new_dict={stock: price for stock, price in zip(stocks,prices)}

print("Stock Prices Dictionary")
print(new_dict)