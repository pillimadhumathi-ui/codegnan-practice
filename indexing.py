
##str="python"
##
##print(str[0])
##
##print(str[2])
##print(str[-1])

##
##s='hello world'
##
##print(s[1])
##
##print(s[-1])
##
##
##
##print(s[1:3])
##
##print(s[1:-1])
##
##print(s[:3])
##
##print(s[2:1])
##
##print(s[:-1])
##
##print(s[::2])
##
##print(s[1::2])
##
##print(s[::-1])


##string1="coding is fun!"
##
##print(len(string1))


##
##str=input("write a vowels;")
##print(str.count("a"))
##print(str.lower())

##
##str=input("write a vowels;")
##if str=="Hello world":
##    print("number of vowels:3")
##
##else:
##    print("nothing")


##
##x=["a","B","c","D","e","F"]
##y=[]
##
##for i in x:
##    if i.islower():
##        y.append(i.upper())
##        
##        
##    else:
##            y.append(i.lower())
##            
##print(y)            
##  
##
##
##
##x="hello world"
##
##vowels = []
##consonants = []
##for i in x:
##    if i in "aeiou":
##        vowels.append(i)
##    else:
##        consonants.append(i)
##print(vowels)
##print(consonants)

##
##x = "Hello WORLD Python"
##
##Uppercase = []
##Lowercase = []
##for i in x:
##     if i.isupper():
##        Uppercase.append(i)
##     elif i != " ":
##         Lowercase.append(i)
##print(Uppercase)
##print(Lowercase)
##
##
##
##
##







##
##----------------------------------------------------------------------------><-----------------------------------------------------><--------------------------------------------------------

##                                                                                      loops



#for: -->syntax

#for temp_var in iterable_data:
    #indetation
    #statement

#for --->keyword
#temp_var --> use temporarily
#in --->membership operator
#iterable_data--->  list,tuple,set,dict,str

##Pardhu
##16:58
##range(start,stop,step)  #stop-1 [samll-big],#step [+]
##range(stop)             #start -->[0] ,stop-1,step [+1]
##range(start,stop)       #step -->[+1] [small-big]
##


##for i in range (1,11):
##    print(i)
##    
##for i in range (1000,2000):
##    print(i)
##    
##
##
##for i in range (1000,-1,-1):
##    print(i)
##
##
##for i in range (0,101,2):
##    print(i)
##    



##
##n=int(input("enter n:"))
##
##
##for i in range(1,11):
##    print(n,"*",i,"=",n*i)

##
##for i in range (20,-1,-1):
##    print(n,"*",i,"=",n*i)
##


##for i in range(97,123):
##    print(chr(i))

##for i in range(65,91):
##    print(chr(i))
##

##for i in range(65,91):
##    print(chr(i))

##for i in range(1,11):
##if i%3==0 and i%5==0:
##     print("fizzbuzz")
##elif i%3==0:
##    print("buzz")
##elif i%5==0:
##    print("fizz")
##else:
##    print(i)


##for i in range(1, 11):
##    if i % 3 == 0 and i % 5 == 0:
##        print("fizzbuzz")
##    elif i % 3 == 0:
##        print("buzz")
##    elif i % 5 == 0:
##        print("fizz")
##    else:
##        print(i)





##    
##n = int(input("Enter number: "))
##
##if n % 5 == 0 and n % 7 == 0:
##    print(n)

##
##n = int(input("Enter number: "))
##
##if n % 3 == 0 or n % 7 == 0:
##    print(n)    
##

##
##data = [10, 20, 30, 40, 50]
##for i in data:
##    print(i)
##
##
##data = ("hello world")
##for i in data:
##    print(i)
##
##
##data = {10, 20, 30, 40, 50}
##for i in data:
##    print(i)
##
##
##data = {"name": "Madhu", "age": 22, "city": "Mahabubabad"}
##for i in data:
##    print(i)

##
##
##x=[10,20,30,40]
##for i in range(len(x)):
##    print(x)
##
##   
##
##x=[1,2,3,4,5,6]
##for i in range(len(x)):
##    print(i,end=" ")
##print()
##y=(1,2,3,4,5,6)
##for i in range(len(y)):
##    print(i,end=" ")
##print()
##a={1,2,3,4,5}
##for i in range(len(a)):
##    print(i,end=" ")
##
##
##
##x=[1,2,3,4,5,7,9,11]
##for i in x:
##    if i%2!=0:
##        print(i,end=" ")
##
##
##x=[1,2,3,4,5,7,9,11]
##for i in x:
##    if i%2==0:
##        print(i,end=" ")
##

##
##x=1,3,5,7,9,11
##x=[]
##for i in x:
##    if i%2!=0:
##        x.append(i)
##
##        print(x)
##

##
##x = [1, 2, 4, 0, 5, 9, 8, 10]
##y = []
##for i in range(len(x)):
##    if i % 2 == 0 and x[i] % 2 != 0:
##        y.append(x[i])
##print(y)
##
##
##x = [1, 2, 4, 0, 5, 9, 8, 10]
##
##y= []
##
##for i in range(len(x)):
##    if i % 2 != 0:
##        y.append(x[i])
##print(y)
##
##
####
## names=input("enter names:")
## s=""
## for i in range(len(names)):
##
##    if i%2==0:
##        print(names[i].upper())
##
##
##
##   if i%2!=0 and x[i]%2==0:
##
##     e.append(x[i])
##
##print(e)
##
##
##
##names=["a","b","c","d","e"]
##s=""
##for i in range(len(names)-1,-1,-1):
##    s+=names[i]
##print(s)    

##work

##x = ["A", "b", "C", "d", "E", "F", "G"]
##y = []
##
##for i in x:
##    if i.isupper():
##        y.append(i.lower())
##    else:
##        y.append(i.upper())
##
##print(y)         
##
##
##x = ["A", "b", "C","d","E","F","G"]
##y = []
##
##for i in x:
##    if i.isupper():
##        y.extend(i.lower())
##    else:
##        y.extend(i.upper())
##
##print(y)   



##
##x="hello world"
##
##vowels = []
##consonants = []
##for i in x:
##    if i in "aeiou":
##        vowels.append(i)
##    else:
##        consonants.append(i)
##print(vowels)
##print(consonants)


##
##x = "hello world"
##
##vowels = []
##consonants = []
##
##for i in x:
##    if i in "aeiou":
##        vowels.append(i)
##    elif i != " ":
##        consonants.append(i)
##
##print(vowels)
##print(consonants)


##
##d = {"john": 500, "hari": 600, "sai": 300, "ram": 250}
##
##x = {}
##
##for i in d:
##    marks = d[i]
##
##    if marks > 500:
##        x[i] = "A"
##    elif marks > 400:
##        x[i] = "B"
##    elif marks > 300:
##        x[i] = "C"
##    else:
##        x[i] = "fail"
##
##print(x)
##--------------------------------------------------------------------------------------------------------


##                                                         date:24-11-2026



##x=["sai","raju","rani","john"]
##
##username=input()
##
##for i in x:
##    if username==i:
##        print("found")
##        break
##
##else:
##    
##    
##   print("not found")



##x=["sai","raju","rani","john"]
##username="raju"
##for i in x:
##    if i==username:
##        continue
##    print(i)
##else:
##    print("completed")


##n=int(input("enter n:"))
##for i in range(1,101):
##    if i%n==0:
##        continue
##    print(i)
##
##n=int(input("enter n:"))
##for i in range(1,60):
##    if i%n==0:
##        continue
##    print(i)
    

##n=int(input("enter n:"))
##
##m=n+2
##
##for i in x:
##    if i==m:
##        print("python")
##        
##    elif i%n==0:
##        
##        
##        continue
##        
##    else:
##
##        
##        print(i)
    



##num=int(input())
##for  i in range(100):
##    if num+2==i:
##        print("python")
##    elif i%num==0:
##        continue
##    elif i==59:
##        break
##    else:
##        pass
        


          
    






     



