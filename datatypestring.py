#  string sequence of characters
# single qoute
name = ' ankitha'
print(name)
#double qoutes
nmae = " ankitha"
print(name)
# triple qoutes
name = """ welcome to python learn programming become a developer """
print(name)
# postive  string indexing
word = " python"
print(word[0])
print(word[1])
print(word[2])
print(word[3])
print(word[4])
print(word[5])
# negative indexing
print(word[-1])
print(word[-2])
print(word[-3])
print(word[-4])
print(word[-5])
#string slicing it mens extracting a portion of a string
word = "python programming"
print(word[0:6])
print(word[7:18])
print(word[:6])
print(word[:18])
print(word[7:])
print(word[::6])
print(word[::-1])
#length of the string
name = "Ankitha"
print(len(name))
# length of the string with space
text = " python programming"
print(len(text))
#methods upper case method
name = "ankitha"
print(name.upper())
# lower case method
name = " ANKITHA"
print(name.lower())
#capitalize method
name = "python programming"
print(name.capitalize())
#Title method
name = "python programming"
print(name.title())
#swapcase method swaping b/w lowre and upper case letters
name = "pyThoN"
print(name.swapcase())
# strip methond used to removing white space
name = "   python  programmimg  "
print(name.strip())
print(name.rstrip())
print(name.lstrip())
#repaceing
name = " i love you a lote "
print(name.replace(" a lote", " so much"))
# find method used return the first position of a substring
name = " python programming"
print(name.find("pro"))
print(name.find("python"))
print(name.find( "java"))
#indexing
name =  "python"
print(name.index("n"))
#counting
text = "banana"
print(text.count("a"))
print(text.count("b"))
print(text.count("n"))