n = int(input("Enter number: "))
s=0
m = n
while n>0:
    r=n%10
    s=s*10+r
    n=n//10
if m==s:
    print("Palindrome")
else:
    print("Not Palindrome")