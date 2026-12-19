import random as rd 
# string related functions
sentence = "The Easylearn Academy"
print(sentence)

print(sentence.upper()) 
print(sentence.lower())
print(sentence.title())
print("want to get length of string",len(sentence))

#update sentence variable (added some space on leading and trailing side)
sentence = "       " + sentence + "        "
print("*",sentence,"*")
print("*",sentence.strip(),"*")
print("*",sentence,"*")

sentence = sentence.strip()
sentence = sentence.replace(" ","")
print(f"{sentence} has only alphabets or number ",sentence.isalnum())
print(f"{sentence} has only alphabets",sentence.isalpha())
print(f"{sentence} has only digits",sentence.isdigit())
print(f"{sentence} has only space",sentence.isspace())
print(f"{sentence} has only lower case letter",sentence.islower())
print(f"{sentence} has only upper case letter",sentence.isupper())

fruits = ['apple','mango','banana','kiwi','orange']
print(fruits)

#join list into string variable as words 
line = " ".join(fruits)
print(line)

chars = "a b c d e f g h i j k l m n o p q r s t u v w x y z A B C D  E F G H I J K L M  N O P Q R S T U V W X  Y Z 0 1 2 3 4 5 6 7 8 9 ! @ # $ % ^ & * ( ) - _ + = . , ? /"

#convert string into list
list = chars.split()
print(list)

rd.shuffle(list)
print("shuffled list")
print(list)

#generate password 
print("".join(list[0:5]))
print("".join(list[0:10]))
print("".join(list[0:20]))


