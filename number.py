n=int(input("enter a number:"))
if n%2==0:
  if n%3==0:
    print("the number is divisible by 2 and 3")
  else:
    print("the number is divisible by 2 but not 3")
else:
  print("the number is not divisible by 2")
