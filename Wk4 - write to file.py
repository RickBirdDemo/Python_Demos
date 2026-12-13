name = input('Enter client name: ')

# open the file - 'a' means "append"
out_file = open('clients.txt', 'a')

# write to the file
out_file.write( name + '\n' )

# close the file
out_file.close()
