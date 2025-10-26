name='dhanya'
for x in name:
    print(x)

for i in range(11):
    print(i)

for i in range(2,11):
    print(i)

n=int(input('n='))
sum=0
for i in range(1,n+1):
    sum=sum+i
    print(sum)

string=input('enter your own string: ')
string2=('')
for i in string:
    string2=i+string2
print('entered string :',string)
print('reversed string: ',string2)

n=25
for i in range(n,0,-1):
    print(i)