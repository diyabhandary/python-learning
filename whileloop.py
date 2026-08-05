# #WAP to print sequence of numbers from 0 to 5.
# i=0
# while i<=5:
#   print(i)
#   i=i+1
# else:
#   print('program completed.')  

#WAP to print hello python 3 times
# i=1
# while i<=3:
#   print('hello python')
#   i=i+1  

#WAP TO PRINT NUMBER SEQUENCE FROM 6 TO 0.
# i=6
# while i>=0:
#   print(i)
#   i=i-1

#WAP TO PRINT EVEN NUMBERS FROM 1 TO 10.
# i=1
# while i<=10:
#   if i%2==0:
#     print(i)
#   i=i+1

#WAP TO PRINT EVEN NUMBERS FROM 1 TO 10 WITHOUT IF CONDITIOTION.
# i=2
# while i<=10:
#   print(i,end=' ')
#   i=i+2

#WAP TO PRINT ODD NUMBERS FROM 1 TO 10
# i=1
# while i<=10:
#   if i%2!=0:
#     print(i,end=' ')
#   i=i+1

#WAP TO PRINT ODD NUMBERS FROM 1 TO 10 WITHPUT THE IF CONDITION
# i=1
# while i<=10:
#   print(i, end=' ')
#   i=i+2

#WAP TO PRINT TABLES OF GIVEN NUMBER
# num=2
# i=1
# while i<=10:
#   print(f'{num}*{i}: {num*i}')
#   i=i+1

#WAP TO FIND SUM OF FIRST FIVE NATURAL NUMBERS
# i=1
# total=0
# while i<=5:
#   total=total+i
#   i=i+1
# print(total)  

#WAP TO FIND SUM OF EVEN NUMBERS FROM 1 T0 10.
# i=1
# total=0
# while i<=10:
#   if i%2==0:
#     total=total+i
#   i=i+1
# print(total)    

#WAP TO FIND SUM OF ODD NUMBERS FROM 1 TO 10.
# i=1
# total=0
# while i<=10:
#   if i%2!=0:
#     total=total+i
#   i=i+1
# print(total)    

#WAP TO FIND SUM OF EVEN NUMBERS AND SUM OF ODD NUMBERS FROM 1 TO 10.
# i=1
# total_even=0
# total_odd=0
# while i<=10:
#   if i%2==0:
#     total_even=total_even+i
#   else:
#     total_odd=total_odd+i
#   i=i+1  
# print(f'total even numbers:{total_even}')
# print(f'total odd numbers:{total_odd}')      

#WAP TO FIND PRODUCT OF EVEN NUMBERS FROM 1 TO 20.
# i=1
# prod=1
# while i <=20:
#   if i%2==0:
#     prod=prod*i
#   i=i+1
# print(prod)    

#WAP TO PRINT ODD NUMBERS FROM 1 TO 20.
# i=1
# prod=1
# while i<=20:
#   if i%2!=0:
#     prod=prod*i
#   i=i+1
# print(prod)    

#WAP TO FIND SUM AND PRODUCT OF EVEN NUMBERS AND ODD NUMBERS FROM 1 TO 10.
# i=1
# sum_even=0
# sum_odd=0
# prod_even=1
# prod_odd=1
# while i <=10:
#   if i %2==0:
#     sum_even=sum_even+i
#     prod_even=prod_even*i
#   else:
#     sum_odd=sum_odd+i
#     prod_odd=prod_odd*i
#   i=i+1
# print(f'even number sum is {sum_even} and product is {prod_even}')   
# print(f'odd number sum is {sum_odd} and product is {prod_odd}')   

#WAP TO FIND NUMBER OF DIGITS PRESENT IN GIVEN NUMBER.
# num=7956
# count=0
# while num>0:
#   count=count+i
#   num=num//10
# print(count)  

#WAP TO PRINT NUMBER SEQUENCE FROM 15 TO 21.
# num=15
# while num<=20:
#   print(num)
#   num=num+1

#WAP TO PRINT NUMBERS WHICH ARE DIVISIBLE BY 3 FROM 1 TO 20.
# num=1
# while num<=20:
#   if num%3==0:
#     print(num)
#   num=num+1

#WAP TO PRINT NUMBERS WHICH ARE DIVISIBLE BY 3 AND 5 FROM 1 TO 20.
# num=1
# while num<=20:
#   if num%3==0 and num%5==0:
#     print(num)
#   num=num+1

#WAP TO PRINT THE NUMBERS WHOSE LAST DIGIT IS PRESENT BETWEEN 6 TO 9 FROM 25 TO 29.
# num=25
# while num<=29:
#   nums=num%10
#   if nums>=6 and nums<=9:
#     print(num)
#   num=num+1  

#WAP TO PRINT EVEN DIGITS FROM GIVEN NUMBER.
# num=348756
# while num>0:
#   digit=num%10
#   if digit%2==0:
#     print(digit,end='')
#   num=num//10  

#WAP TO PRINT ODD DIGITS FROM GIVEN NUMBER.
# num=348756
# while num>0:
#   digit=num%10
#   if digit%2!=0:
#     print(digit,end='')
#   num=num//10  

#WAP TO PRINT EVEN DIGITS FROM GIVEN NUMBER, IF DIGIT IS GREATER THAN 4.
# num = 348756
# while num>0:
#   digit = num%10
#   if digit%2==0 and digit>4:
#     print(digit,end='')
#   num=num//10

#WAP TO PRINT SUM OF DIGITS FROM GIVEN NUMBER.
# num = 5687
# total=0
# while num>0:
#   digit=num%10
#   total=total+digit
#   num=num//10
# print(total)  

#WAP TO FIND SUM OF EVEN DIGITS FROM GIVEN NUMBER.
# num=5687
# total=0
# while num>0:
#   digit=num%10
#   if digit%2==0:
#     total=total+digit
#   num=num//10
# print(total)    

#WAP TO PRINT PRODUCT OF ODD DIGITS AND SUM OF EVEN DIGITS FROM GIVEN NUMBER.
# num=5872
# prod_odd=1
# sum_even=0
# while num>0:
#   digit = num%10
#   if digit % 2!=0:
#     prod_odd=prod_odd*digit
#   else:
#     sum_even=sum_even+digit  
#   num=num//10  
# print(f'product of odd digits:{prod_odd}')
# print(f'product of even digits:{sum_even}')

#WAP TO FIND SUM AND PRODUCT OF ALL THE DIGITS FROM GIVEN NUMBER.
# num=5872
# total=0
# product=1
# while num>0:
#   digit=num%10
#   if digit %2!=0:
#     product=product*num 
    
#   else:
#     total=total+num 
#   num=num//10  
# print(f'sum is {total}')
# print(f'product is{product}')   

#WAP TO REVERSE A NUMBER.
