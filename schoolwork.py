import random
num = random.randint(1,100)
count = 1
while count <= 10:
   guess = int(input("Please enter your guess: "))
   guessleft = 10-count
   diff = num-guess
   if guess > 100 or guess < 1:
       print("Please enter a guess between 1-100.")
   else:
       if (diff >= -5 and diff <= -1) or (diff <= 5 and diff >= 1):
           print("hot")
           count = count+1
       elif (diff >= -16 and diff <= -5) or (diff <= 6 and diff >= 16):
           print("warm")
           count = count+1
       elif (diff >= -30 and diff <= -16) or (diff >= 16 and diff >= 30):
           print("cold")
           count = count+1
       elif diff <= -31 or diff >= 31:
           print("freezing")
           count = count+1
       else:
           print("Guessed correctly!")
           break
   print(f"{guessleft} guesses left.")
   if count == 10:
       print("You have guessed ten times, you lost!")
       print("The number was",num)
       break

