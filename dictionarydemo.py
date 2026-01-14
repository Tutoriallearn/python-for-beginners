d= {"key":"value"}
#print(d)
d1= dict(key = "value")
#print(d1)

d2= {"name": "Hareshyam","email": "hareshyam@gmail.com"}
#print(d2.get("name"))
#print(d2.get("email"))
#print(d2["name"])
d2["phoneno"]= 96447483838

d2.update({"name":"shyamlal","email":"shymlal@gmail.com","phoneno": 647483393939})
#del d2["phoneno"]
#popupdict= d2.pop("name")
keysdict= d2.keys()
valuesdict= d2.values()
items = d2.items()
'''for key,value in items:
    print(key,value)'''
print("surname" in d2)
#print(items)
#print(keysdict)
#print(valuesdict)