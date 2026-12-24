userReply = input( "Do you need to ship a package? (Enter yes or no)")
if userReply == "yes" :
    print("We can help you ship that package!")
else:
    print("thank you, please come back when you're ready to ship")
userReply= input("Would you like to buy stamps, buy an envelope, or make a copy? (enter stamps, envelop, or copy)")
if userReply == "stamps":
    print("we have may stamp designs to choose from")
elif userReply == "envelope" :
    print("we have many envelope sizes tp choose from")
elif userReply == "copy" :
    copies = input (" how many copies would you like? (enter a number)")
    print("Here are {} copies.".format(copies))
else:
    print("thank you, please come again")



