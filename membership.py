print("---string membership analyzer---")
sentence=input("Enter a sentence:")
while True:
    print("\n Menu \n")
    print("1.search a word\n")
    print("2.search a character\n")
    print("3.spam detection\n")
    print("4.email identification\n")
    print("5.display sentence\n")
    choice=int(input("Enter your choice:"))
    if choice==1:
        word=input("Enter a word")
        if word in sentence:
            print("word is found this sentence")
        else:
            print("word is not found this sentence")
    elif choice==2:
        character=input("Enter a character")
        if character in sentence:
            print("character is found this sentence")
        else:
            print("character is not found this sentence")
    elif choice==3:
        spam=["free","offer","lucky"]
        message=input("Enter a message")
        if message in spam:
            print("spam is detected")
        else:
            print("spam is not detected")
    elif choice==4:
        if "@" in sentence and ".com" in sentence :
            print("email is found this sentence")
        else:
            print("email is not found this sentence")
    elif choice==5:
        print("the sentence is "+sentence)
    else :
        print("exit")
