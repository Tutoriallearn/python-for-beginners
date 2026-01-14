s= {2,3,5,7,9}
s1={3,102,203,405}
convertsetlist= set([34,34,35,56,78,89])

convertsetlist.add(100)

convertsetlist.update([9,45,67,88])
#convertsetlist.remove(67)
convertsetlist.discard(107)
#convertsetlist.pop()
convertsetlist.clear()
#print(convertsetlist)
#print(s | s1)
#print(s & s1)
#print(s - s1)
print(s.issubset(s1))