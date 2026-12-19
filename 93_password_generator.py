#create function generatePassword which generate password of given length
import random as rd 
import string as st 
def generatePassword(length=10):
    seeds = st.digits + st.ascii_lowercase + st.ascii_uppercase + st.punctuation
    # print(seeds)
    seeds = list(seeds) #convert string into list
    rd.shuffle(seeds)
    return "".join(seeds[0:length])

password = generatePassword()
print(password)
print(generatePassword(20))
print(generatePassword(30))