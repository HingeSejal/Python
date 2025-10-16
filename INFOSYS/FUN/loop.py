list_of_airlines=["AI","EM","BA"]

print("Iterating the list using range()")
for index in range(0,len(list_of_airlines)):
    print(list_of_airlines[index])

print("Iterating the list using keyword in")
for airline in list_of_airlines:
    print(airline)

airline="AI"
if airline in list_of_airlines:
    print("Airline found")
else:
    print("Airline not found")

#access new list                                 
list_of_airlines=["AI","SJ","JA","EM","AA"]
new_list=list_of_airlines[1:4]
print(new_list)
new_list=list_of_airlines[-4:-1]
print(new_list)
new_list=list_of_airlines[-6:2]
print(new_list)