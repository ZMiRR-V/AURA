import random
from datetime import datetime
running=True
while running:
   

    print("AURA initializing...")
    print("AURA ONLINE.")
    def shut_down():
        print("Goodbye Boss.")
    running=False


    def show_time():
        time=datetime.now()
        new_time=time.strftime("%H:%M:%S")
        print(f"The time is {new_time}")
    
    def show_date():
        date=datetime.now()
        new_date=date.strftime("%d/%m/%Y")
        print(f"Today is {new_date}")

    def tell_jokes():
        jokes=["A","B","C","D","E"]
        chosen_joke=random.choice(jokes)
        print(chosen_joke)
# The user interface begins
    
    user_password=input("Hello, and welcome." \
    "I am AURA." \
    "Please input password: ")
    if user_password=="Heyy":
        print("Welcome back boss.")
        zmirr_action=input("What would you like for me to do today sir? " \
        "Available actions include" \
        "> DATE" \
        "> TIME" \
        "> JOKES" \
        "> EXIT  ")
        action=zmirr_action.lower()
        if action=="exit":
            shut_down()
        if action=="time":
            show_time()
        if action=="date":
            show_date()
        if action=="jokes":
            tell_jokes()
            another_joke=input("Would you like to hear another joke sir? ")
            another=another_joke.lower()
            if another=="ÿes":
                print("Alright sir.")
                tell_jokes()
            elif another=="no":
                print("Alright sir.")
                print("I'll be going offline now boss." \
                "Have a nice rest of your day.")


    else:
        max_trials=3
        count=0
        while count<max_trials:
            print("Password is wrong. please try again")
            user_trial=input("Plesae input the password: ")
            print(f"You entered: {user_trial}")
            if user_trial=="Heyy":
                print("The password is correct." \
                "Welcome back Boss.")
                break
        
            count=count+1
            print(f"Incorrect password. You have {max_trials-count} number of attempts left.")
            if max_trials==count:
                print("You are not ZMiRR. You have been locked out of creators segment of the AURA program." \
                "You only have access to a user segment.")
                new_user_name=input("What is your name? ")
                print(f"Nice to meet you {new_user_name}. I am AURA.")
                new_user_action=input(f"What would you like me to do for you? " )
       



        





