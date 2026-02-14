#!/bin/python3

#importing
print("importing is important:")
import sys #this is system function and parameters
from datetime import datetime
print(datetime.now())
from datetime import datetime as dt #importing with aliases
print(dt.now())
def new_line():
	print('\n')

new_line()

#Advanced strings
print("Advance strings")
my_name = "Alex"
print(my_name[0]) #first initial
print(my_name[-1]) #last letter
sentence = "This is a sentence"
print(sentence[:4]) #the first word
print(sentence[-8:]) #the last word

print(sentence.split()) #split sentence by  the delimiter space
sentence_split = sentence.split()
sentence_join = ' '.join(sentence_split)
print(sentence_join)
print('\n'.join(sentence_split))

quoteception = "I said, 'give me all the money'"
print (quoteception)
quoteception ="I said, \"give me all the money\""
print (quoteception)

print("A" in "Apple")
letter = "a"
word ="Apple"
print (letter.lower() in word.lower()) 
word_two ="Bingo"
print((letter.lower() in word.lower()) and not (letter.lower() in word_two.lower()))
too_much_space = "                   hello                  "
print(too_much_space.strip())

full_name ="Alex Ouma"
print(full_name.replace("Ouma", "Barasa"))
print(full_name.find("Alex"))

movie="The Hangover"
print("My favourite movie is {}.".format(movie))

def favourite_book(title, author):
	fav ="My favourite book is \"{}\", which is writen by {}.".format(title, author)
	return fav
print(favourite_book("The Great Gatby", "F.Scott Fitzgelard"))

new_line()
#Dictionaries
print("Dictionaries are keys and values:")
#[]-list
#()- Tuples
#{} -Dictionaries
Drinks = {"White Russians": 7, "Old Fashion":10, "Lemon Drop":8, "Buttery Nipple":6} #Drink is key, price is value
print(Drinks) 

employees ={"Sales":["Faith", "Malde", "Hash", "Arthi"], "Designer":["Priyal", "Rossete", "Yvonne"], "IT":["Alex"], "Manager":["Tinu"]}
print(employees)
employees["procurement"] = ["Aggrey", "Rashmi"] #add key: value pair
print(employees)
employees.update({"Account's":["Mrunali", "Fridah", "Brian"]})
print(employees)
Drinks["White Russians"] =8
print(Drinks)
print(Drinks.get("White Russians"))
print(Drinks.get("Alex"))
movies = ["When harry met Sally", "The hangover", "The Perk of being a wallflower", "The Exorcist"]
person = ["Health", "jakes", "Leah", "jeff"]
combined =zip (movies, person)
movies_dictionaries = {key:value for key, value in combined}
print(movies_dictionaries)

