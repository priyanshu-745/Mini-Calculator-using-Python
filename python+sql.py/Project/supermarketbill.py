'''
Dictionary--->storing item price
list--->storing purchased items
loop--->repeating until user exits
Datetime--->printing date and time on the bill 
'''

from datetime import datetime

name=input('Enter your name:')

#display purpose
lists='''
sugar RS 20/kg
rice  RS 50/kg
atta  RS 30/kg
cashew  RS 20/kg
shampoo RS 10/each
poha  RS 40/kg
dove  RS 45/each

'''

#Price Declaration 

price=0
pricelist=[]
totalprice=0
Finalprice=0
ilist=[]
qlist=[]
plist=[]

items={'sugar' : 20,
'rice': 50,
'atta': 30,
'cashew': 20,
'shampoo': 10,
'poha': 40,
'dove': 45}

option=int(input("For list of items press 1:"))
if option==1:
    print(lists)

for i in range(len(items)):
    inpl=int(input("If you want to buy Press 1 or Press 2 to exit"))
    if inpl==2:
        break
    if inpl==1:
        item=input("Enter your items:").lower()
        quantity=int(input("Enter quantity:"))

        if item in items.keys():
            price=quantity*items[item]
            pricelist.append((item,quantity,price))
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            Finalprice=gst+totalprice
        else:
            print("The Items isn't available")

    else:
        print("Please enter a Valid Input")
inp=input("Do you want to print final bill?(Yes/No)").lower()
if inp=='yes' and Finalprice != 0:
    print(25*'-','VMART',25*'-')
    print("Customer Name:",name,' '*20,"Date:",datetime.now())
    print(75*"=")
    print('SNO', '\t','items','\t','Qty','\t','Price')

    for i in range(len(pricelist)):
        print(i+1,'\t',ilist[i],'\t',qlist[i],'\t',plist)
    print(75*'-')
    print("Total Amount:","RS",totalprice)
    print("GST(5%):",'RS',gst)
    print(75*'-')
    print("Final Amount:","RS",Finalprice)
    print(75*'-')
    print("Thanks for visiting!")

