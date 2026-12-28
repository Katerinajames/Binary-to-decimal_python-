
print("Convert a binary number to decimal")

while True:
    binary = input("Enter a binary number:")
    try:
        k = int(binary, 2)
        break
    except ValueError:
        print("Try again, a binary number has only 0 and 1")

print("Our decimal number is %d" % k)
