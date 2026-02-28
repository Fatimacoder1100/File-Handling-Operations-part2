#with() function
with open('Fatima.txt', 'w') as file:
    file.write('Hello, this is a test file.')
file.close()

#split() function
with open('Fatima.txt', 'r') as file:
    data = file.readlines()
    print("Lines in the file are.....")
    for line in data:
        word = line.split()
    print(word)
file.close()

