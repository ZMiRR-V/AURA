import random
from datetime import datetime

running=True
while running:
    print("Initializing AURA...")
    print("AURA ONLINE")

    
    print("Hello, I'm  AURA.")
    name=input("What's your name? ")
    if name=="Zmirr":
        print("Welcome back boss.")
        Zmirr_action=input("What would you like for me to do boss? " \
        "AVAILABLE ACTIONS" \
        "> DATE" \
        "> TIME" \
        "> LOCATION" \
        "> JOKES" \
        "> EXIT"
        "> PLEASE SELECT ONE OF THE FOLLOWING ACTIONS: ")
        if Zmirr_action=="exit":
            print("It was glad to have you here boss. Do come again.")
            running=False
        elif Zmirr_action=="TIME":
            print("Give me a moment sir, I'll get you the time in a moment.")
            now=datetime.now()
            new_now=now.strftime("%H:%M:%S:")
            print("The time is:", new_now)
            after_time=input("What would you like for me to do now? ")
            if after_time=="nothing":
                print("No problem boss. I'ld be turning off now." \
                "Have a nice rest of your day")
                break
            else:
                print("That's cool sir." \
                "However my code is still under development and I can't continue beyond this point." \
                "I apologize sir." \
                "Have a nice rest of your day.")
                break
        

        elif Zmirr_action=="JOKES":
            print("Sure Boss, I'll tell you a joke.")
            jokes=["A","B","C","D","E","F",]
            chosen_joke=random.choice(jokes)
            print(chosen_joke)
            joke_response=input("Did you like the joke boss? yes or no: ")
            if joke_response=="yes":
                print("I'm glad you did sir.")
                joke_ask=input("Would you like to hear another? yes or no: ")
                if joke_ask=="yes":
                    chosen_joke_again=random.choice(jokes)
                    print(chosen_joke_again)
                    ask_zmirr_again=input("What else would you like me to do? ")
                    print("That's cool sir." \
                    "However my code is still under development and I can't continue beyond this point." \
                    "I apologize sir." \
                    "Have a nice rest of your day.")
                    break


                else:
                    print("Alright Boss.")
                    ask_zmirr=input("What would you like for me to do now? ")
                    if ask_zmirr=="nothing":
                        print("No problem boss. I'ld be turning off now." \
                        "Have a nice rest of your day")
                        break
                    else:
                        print("That's cool sir." \
                        "However my code is still under development and I can't continue beyond this point." \
                        "I apologize sir." \
                        "Have a nice rest of your day.")
                        break

            

        elif Zmirr_action=="LOCATION":
            print("Alright Sir.")
        

        elif Zmirr_action=="DATE":
            print("Alright, I'll tell you the date Boss.")
            today=datetime.now()
            today_today=today.strftime("%d/%m/%Y")
            print("Today's date is", today_today)
            after_date=input("What would you like for me to do now? ")
            if after_date=="nothing":
                print("No problem boss. I'ld be turning off now." \
                "Have a nice rest of your day")
                break
            else:
                print("That's cool sir." \
                "However my code is still under development and I can't continue beyond this point." \
                "I apologize sir." \
                "Have a nice rest of your day.")
                break
        
        else: 
            print("Apologies, I do not umderstand the command.")

    else:
        print("You have a lovely name," + name)
        exit=input("Would you like to continue? Please input yes or no: ")
        if exit=="yes":
            running=True
            user_action=input("That's great. What would you like to do now? "
        "AVAILABE ACTIONS"
        "> DATE"
        "> TIME"
        "> PLEASE SELECT ONE OF THE FOLLOWING ACTIONS: ")
            if user_action=="DATE":
                print("Alright, I'll tell you the date.")
    
            elif user_action=="TIME":
                print("I'll get you the time in a moment.")
            
            else: 
                print("Apologies, I do not umderstand that command.")
        elif exit=="no":
         print("Alright, it was nice having you, " + name )
         print("Do come again. Bye")
         running=False
        else:
            print("Apologies, I don't understand that command.")

    