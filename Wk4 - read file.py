# open the file
input_file = open('clients.txt', 'r')

# read each line
for line in input_file:
    name = line[:-1]
    print( name )

# close the file
input_file.close()