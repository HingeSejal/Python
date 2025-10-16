#new method for dictionary
d1={1,2,3}
d2={4,5,3}
print(d1.union(d2))
print(d1.issubset(d2))

#intro to fun dict
d3=dict(one="seja",two="gau",three="raju")
print(d3)
#OR
d1=dict(input().split('-') for x in range(3))
print(d1)
d2={input("enter a key:"):input("enter a value:") for x in range(3)}
print(d2)