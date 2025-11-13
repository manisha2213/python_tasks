num = int(input("Enter a number: "))

if num < 2:
    print("Not Prime")
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")




Synopsis:
* Takes a list of numbers as input.
* Processes the numbers to find what’s needed.
* Applies basic conditions or filtering.
* Shows the final result after processing.

