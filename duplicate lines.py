#checking for duplicate lines in a file

#creating the output file
output_file = open('Updated.txt', 'w')

#reading the input file
input_file = open("repeated.txt", 'r')

#holds lines already seen
lines_seen_so_far = set()
print("Removing duplicates from th file....")

#iterating each line in the file
for line in input_file:
    if line not in lines_seen_so_far:
        #write the line to output file
        output_file.write(line)
        #add the line to the set of seen lines
        lines_seen_so_far.add(line)

#closing the files
input_file.close()
output_file.close()