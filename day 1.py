##f####a=(10,20,30,40,50,10,20,30)
####print(a)

####a=[10,20,30]
####print(type(a))
####
####a=[10,20,30,40,50]     
####a[1]=100
####print(a)


######a=(10,20,30,10,40)
######print(a.count(10))
######
######a.count(10)
######
######




####a=(10,20,30,40,20)
####print(a.index(20))
####
####print(a.index(40))
####
####


##print(int(10.8))
##
##a=10
##print(isinstance(a,int))
##print(isinstance(a,str))
##print(isinstance(a,float))
##print(isinstance(a,complex))





####number=int(input("enter number:"))
####if number>10:
####    print("Greater")
####
####else:
####    print("Not Greater")



##n=int(input("enter number:"))
##if n>0:
##    print("positive")
##elif n<0:
##    print("negative")
##else:
##    print("zero")

    
##age=int(input("enter age:"))                     

##if 0<=age<=12:
##    print("child")
##elif 13<=age<=19:
##    print("Teenage")
##elif 20<=age<=59:
##    print("Adult")
##else:
##    print("senior citizen")





##num=int(input("enter a number:"))
##if num>10:
##    print("Greater print")
  
    
##number=int(input("enter a number:"))
##if number%2==0:
##    print("Even")
##else:
##    print("Odd")



##marks=int(input("enter marks:"))
##if marks>=35:
##    print("pass")
##else:
##    print("Fail")
##
    

##number=int(input("enter a number:"))
##if number>0:
##    print("Positive")
##elif number<0:
##    print("Negative")
##else:
##    print("Zero")


##age=int(input("enter age:"))
##
##if age<12:
##    print("Chuld")
##elif age<13:
##    print("Teenage")
##elif age<59:
##    print("adult")
##else:
##    print("senior citizen")



##year=int(input())
####is this year is leap year or not?
##
##if year%4==0 and year%100!=0 or year%400==0:
##    print("leap year")
##else:
##    print("not a leap year")



##marks=int(input("enter marks:"))
##if 90<=marks<100:
##    print("A")
##elif 80<=marks<=90:
##    print("B")
##elif 60<=marks<=80:
##    print("C")
##else:
##    print("Fail")


    
##number=int(input("enter  number"))
##
##if num>0:
##    print("Positive")
##elif num<0:
##    print('"negative)
##
##else:
##    print("Zero")

##
##a, b, c = map(int, input("Enter three numbers: ").split())
##
##if a > b and a > c:
##    print(a, "is greatest")
##elif b > a and b > c:
##    print(b, "is greatest")
##else:
##    print(c, "is greatest")





##
##data = {'John': 23456, 'sai': 34567, 'raju': 87654}
##
##username = input("Enter username: ")
##password = int(input("Enter password: "))
##
##if username in data and data[username] == password:
##    print("Valid")
##else:
##    print("Not Valid")



##if username in data and data[username] == password:
##    print("Valid")
##else:
##    print("Not Valid")





##mens=["pants","shirts","shorts"]
##womens=["tops","dupata","dreeses"]
##option=int(input("1.mens 2.womens:"))
##
##if option==1:
##    print(mens)
##    choose=int(input("select size:"))
##    if choose>=32 and choose<=38:
##        print("avaialble")
##    else:
##        print("not avialble")
##
##else:
##    print(womens)
##    choose=int(input("1.size 2. colors"))
##    colors=["red","blue","green"]
##    if choose==1:
##        size=int(input())
##        if choose>=32 and choose<=38:
##            print("avaialble")
##    else:
##        print(colors)







##name=input("Enter name:")
##units=int(input("Enter units:"))
##
##if units<=100:
##    bill=units*5
##elif units<=200:
##    bill=units*6
##elif units<=500:
##    bill=units*10
##
##
##print("TSSNPDCL")
##print("name:",name)
##print("units",units)
##print("bill:",bill)



##username = input("Enter username: ")
##
##if username == "Madhu":
##    password = input("Enter password: ")
##
##    if password == "12345":
##        print("Login successful")
##    else:
##        print("Wrong password")
##
##else:
##    print("Username not found")




##bill_info = {
##    "date": "02/10/2022",
##    "time": "10:07",
##    "bill_no": "0074",
##    "ero_no": "015",
##    "ero": "GACHIBOWLI",
##    "sec": "VASANTH NAGAR",
##    "area_code": "22009B",
##    "grp": "M",
##    "sc_no": "22009 09811",
##    "usc": "110008695",
##    "name": "Ankith Reddy",
##    "addr": ["16-2-88", "S S COLONY", "HYDER NAGAR"],
##    "cat": "1A DOMESTIC",
##    "load": "2.00KW",
##    "meter_no": "12806662",
##    "mf": 1.00,
##    "ph": 1,
##}
##
##readings = {
##    "prev_kwh": 8876,
##    "pres_kwh": 8970,
##    "prev_date": "02/Sep/22",
##    "pres_date": "02/Oct/22",
##    "prev_status": "01",
##    "pres_status": "01",
##    "days": 30,
##    "rmd": 1.72,
##}
##
##charges = {
##    "ENERGY CHARGES": 233.90,
##    "FIXED CHARGES": 20.00,
##    "CUST CHARGES": 70.00,
##    "ELECTRICI DUTY": 5.64,
##    "EDINT": 0.02,
##    "ADDL. CHARGES": 0.00,
##    "ACD SURCHARGES": 0.00,
##    "Int on SD": 0.00,
##}
##
##arrears_before = 0.00
##arrears_after = -10.00
##acd_due = 0.00
##
##units = readings["pres_kwh"] - readings["prev_kwh"]
##bill_amount = sum(charges.values())
##net_amount = round(bill_amount)
##loss_gain = net_amount - bill_amount
##total_amount = net_amount + arrears_before + arrears_after
##total_due = total_amount + acd_due
##
##width = 40
##print("=" * width)
##print("TSSPDCL".center(width))
##print("ELECTRICITY".center(width))
##print("BILL-CUM NOTICE".center(width))
##print("=" * width)
##
##print(f"DT: {bill_info['date']:<16} TI: {bill_info['time']}")
##print(f"BILL NO: {bill_info['bill_no']:<11} ERONo: {bill_info['ero_no']}")
##print(f"ERO: {bill_info['ero']}")
##print(f"SEC: {bill_info['sec']}")
##print(f"AREA CODE: {bill_info['area_code']:<10} GRP: {bill_info['grp']}")
##print("-" * width)
##
##print(f"SC. NO: {bill_info['sc_no']}")
##print(f"USC   : {bill_info['usc']}")
##print(f"NAME  : {bill_info['name']}")
##print(f"ADDR  : {bill_info['addr'][0]}")
##for line in bill_info["addr"][1:]:
##    print(f"        {line}")
##print(f"CAT: {bill_info['cat']}")
##print(f"CONTRACTED LOAD: {bill_info['load']}")
##print(f"METER NO: {bill_info['meter_no']}")
##print(f"MF: {bill_info['mf']:.2f}   PH: {bill_info['ph']}")
##print("-" * width)
##
##print(f"{'':<12}{'PREVIOUS':<12}{'PRESENT'}")
##print(f"{'KWH :':<12}{readings['prev_kwh']:<12}{readings['pres_kwh']}")
##print(f"{'DATE:':<12}{readings['prev_date']:<12}{readings['pres_date']}")
##print(f"{'STATUS:':<12}{readings['prev_status']:<12}{readings['pres_status']}")
##print(f"\nUNITS: {units:<12} DAYS: {readings['days']}")
##print(f"RMD  : {readings['rmd']:.2f}")
##print("-" * width)
##
##for label, amount in charges.items():
##    print(f"{label:<25}: {amount:>10.2f}")
##
##print(f"{'BILL AMOUNT':<25}: {bill_amount:>10.2f}")
##print(f"{'LOSS/GAIN':<25}: {loss_gain:>10.2f}")
##print(f"{'NET AMOUNT':<25}: {net_amount:>10.2f}")
##print("ARREARS")
##print(f"{'AS ON 31-03-22':<25}: {arrears_before:>10.2f}")
##print(f"{'AFTER 01-04-22':<25}: {arrears_after:>10.2f}")
##print(f"{'TOTAL AMOUNT':<25}: {total_amount:>10.2f}")
##print(f"{'A.C.D DUE':<25}: {acd_due:>10.2f}")
##print("-" * width)
##print(f"{'TOTAL DUE':<25}: {total_due:>10.2f}")
##print("-" * width)
##
##print("DUE DATE    : 16-Oct-2022")
##print("DIS DATE    : 30-Oct-2022")
##print("LAST PAID DT: 24/08/2022")
##print("=" * width)    
##

##current_bill=("APSPDCL ")
##a=("ELECTRICITY BILL")
##
##x=current_bill.center(50,"_")
##y=a.center(50,"-")
##
##print(x)
##print(y)
##
##print("---------------")
##
##name=str(input("enter your name:"))
##units=int(input("enter units:"))
##if units>=1 and units<=100:
##    print("perunit 5rs")
##    price=5
##elif units>= 101 and units<=200:
##    print ("perunits 6rs")
##    price=6
##elif units>= 201 and units<=500:
##   print("perunits 10rs")
##   price=10
##else:
##  print("invalid")
##  price=0
##if units>1 and units<500:
##    total=units*price
##   print("final price:",total)







##km = int(input("Enter kilometers: "))
##
##if km <= 6:
##    amount = km * 5
##
##elif km <= 12:
##    amount = 30 + (km - 6) * 6
##
##elif km <= 20:
##    amount = 30 + 36 + (km - 12) * 8
##
##elif km <= 30:
##    amount = 30 + 36 + 64 + (km - 20) * 10
##
##else:
##    amount = "Ride not possible"
##
##print("Amount:", amount)




##college = input("College vachara? ")
##if college == "yes":
##    print("College found")
##
##else:
##    blocks = input("Blocks vachara? ")
##
##    if blocks == "yes":
##        print("Blocks found")
##
##    else:
##        floors = input("Floors vachara? ")
##
##        if floors == "yes":
##            print("Floors found")
##
##        else:
##            classes = input("Classes vachara? ")
##
##            if classes == "yes":
##                print("Classes found")
##
##            else:
##                print("Not came")
##


college = input("College:")
if college == "yes":
    block = input("Block:")
    if block == "yes":
        floor = input("Floor:")
        if floor == "yes":
            classroom = input("Class:")
            if classroom == "yes":
                print("Person in class")
            else:
                print("Person in floor")
        else:
            print("Person in block")
    else:
        print("Person in college")
else:
    print("Person not came to college")



##
##floor=int(input("enter number:"))
##
##
##
##current = 3
##total_floors = 6
##
##direction = input("Enter up or down: ")
##steps = int(input("Enter number of floors: "))
##
##if direction == "up":
##    if current + steps <= total_floors:
##        print("You are on floor:", current + steps)
##    else:
##        print("We can't move")
##
##elif direction == "down":
##    if current - steps >= 0:
##        print("You are on floor:", current - steps)
##    else:
##        print("We can't move")









































