rows = 5

for i in range(1, rows + 1):
    # print leading spaces
    print(" " * (rows - i) + "* " * i)
# inverted_full_pyramid_alphabet.py

rows = 5

for i in range(rows, 0, -1):
    # Print leading spaces
    print(" " * (rows - i), end="")
    
    # Print alphabets
    for j in range(i):
        print(chr(65 + j), end=" ")
    
    print()


    
