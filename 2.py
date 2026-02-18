# Problem 2: The Fibnacci sequence adds the previous 2 terms to generate each term, with the first 2 terms
#            being 1 and 2. Find the sum of even terms smaller than 4 million in the sequence


sequence = [1,2]
index = 1

# Generate Fibonacci terms less than 4 mil
while sequence[index] < 4000000:
    sequence.append(sequence[index] + sequence[index-1])
    index += 1
    


# Add even numbers
sum = 0 
for number in sequence:
    if number % 2 == 0:
        sum += number
print(sum)