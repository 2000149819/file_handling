file1 = open('file1.txt', 'r')
print(file1.read())
file1.close()

file2 = open('file1.txt', 'w')
file2.write('Hi, welcome to Avishkas file')
file2.close()

file3 = open('file1.txt', 'a')
file3.write(' My favorite color is green. I am 13 years old. I am in 7th grade.')
file3.close()