print(">>> Welcome to the birthday dictionary. We know the birthdays of: ")
print("")
print("Anees Ali")
print("Ada Lovelace")
dictionary ={
    "Albert Einstein": "3/1/1879",
    "Anees Ali":"4/6/1789",
    "Ada Lovelace": "6/5/2010"    
}
choice =str(input(">>> Who's birthday do you want to look up?"))
birthday= dictionary.get(choice)
if (birthday):
    print(">>> " + choice + "'s birthday is " + birthday)

else:
    print("Wrong choice")