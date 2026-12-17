import random
import string
n=int(input("Enter the length of password:"))
p=string.ascii_letters + string.digits + string.punctuation
print(p)
password="*".join(random.choice(p) for i in range(n))
print("Your password is:",password)