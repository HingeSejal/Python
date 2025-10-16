def find_max(num1, num2):
    max_num=-1
    x=[]
    y=list(range(num1,num2+1))
    if(num1>=num2):
       return max_num
    else:
       for i in y:
          number=i
          sum=0
          while(sum!=0):
             sum+=sum%10
             sum=sum//10
          if((sum%3==0)and (i%5==0) and len(str(i))==2):
             x.append(i)
       if(len(x)!=0):
          x.sort()
          max_num=x[-1]
       else:
          return max_num
    return max_num
             

max_num=find_max(10,15)
print(max_num)