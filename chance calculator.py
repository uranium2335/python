import random

name = 0

heads_count = 0 # Variable to keep track of the number of heads
tails_count=0

while name < 100:
    name += 1
    output = random.randint(0, 1)

    if output == 1:
        print("Heads")
        heads_count += 1  # Increment the heads count
    else:
        print("Tails")
        tails_count+=1

print(f"Number of heads: {heads_count}")
print(f"Number of tails: {tails_count}")

hprobability=heads_count/name
hProbability=hprobability*100
print(f"chance of heads: {hProbability}%")

tprobability=tails_count/name
tProbability=tprobability*100
print(f"chance of tails: {tProbability}%")