'''a=20
if a> 18:
    print("Hello world")'''
#Normal conditional statement
"""age = 66
if age <18:
    print("Minor")
elif age<65:
    print("Adult")
else:
    print("senior")"""

#Nested conditional statement
'''number = 11
if number >0:
    print("positive")
    if number%2 == 0:
        print("Even")
    else: 
        print("Odd")'''

#Break and continue use loop

'''for i in range(10):

    if i == 2:
        continue
    print(i)'''

'''for i in range(20):
    if i == 7:
        break
    print(i)'''

#While loop 

'''count = 0
while count<5:
    print(count)
    count+= 1'''

#Range 

#r= list(range(5))
#reverse= list(range(5,0,-1))
#print(7 in r)

'''trisquare= [x for x in range(5) if x%2 == 0]
print(trisquare)'''

#print(len(list(range(1,10,2))))


class MyRange:
    def __init__(self,start,end):
        self.current= start
        self.end = end

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current<self.end:
            result= self.current
            self.current+=1
            return result
        else:
            raise StopIteration
        
my_range= MyRange(1,10)
for number in my_range:
    print(number)

