card_number=str(input("Enter your credit card number"))
reversed=""
checker=int(card_number[len(card_number)-1])

for letter in range(len(card_number)-1):
    reversed=card_number[letter]+reversed

sum=0
for letter in range(len(reversed)):
    double=0
    if letter%2==0:
        double=2*int(reversed[letter])
        if double>9:
            double-=9
        sum+=double
    else:
        sum+=int(reversed[letter])
        
sum+=checker
if sum%10==0:
    print("Valid")
else:
    print("Invalid")