f1=open("input.txt","r")
f2=open("output.txt","w")
n=int(f1.read())
for i in range(1,n+1,2):
    f2.write(" "*((n-i)//2)+"*"*i+"\n")
for i in range(n-2,0,-2):
    f2.write(" "*((n-i)//2)+"*"*i+'\n')
f1.close()
f2.close()
