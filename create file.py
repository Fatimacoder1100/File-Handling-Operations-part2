#create a file
new_file = open('new_file.txt', 'x')
new_file.close()

#check if exists 
import os
print("checking if the file exists or not .....")
if os.path.exists('my_file.txt'):
    os.remove('my_file.txt')
else:
    print("The file does not exist....")

#if does not exists create a file
my_file = open("my_file.txt", "w")
my_file.write("This is a new file created...")
my_file.close()

#delete a file
os.remove('Fatima.txt')

#delete a folder
os.rmdir('Folder')