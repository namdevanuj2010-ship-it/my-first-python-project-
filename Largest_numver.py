# Teen number lena
a = int(input("Pehla number daalo: "))
b = int(input("Dusra number daalo: "))
c = int(input("Teesra number daalo: "))

# Check karna kaun bada hai
if a >= b and a >= c:
    print("Sabse bada number hai:", a)
elif b >= a and b >= c:
    print("Sabse bada number hai:", b)
else:
    print("Sabse bada number hai:", c)
  
