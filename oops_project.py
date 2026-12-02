class chartbook:
    __user_id = 0

    def __init__(self):
        self.id = chartbook.__user_id
        chartbook.__user_id += 1
        self.__name = "Default User"

        self.user_name = ""
        self.password = ""
        self.loggin = False

        # self.menu() this direct call main menu this rough.py

    def get_name(self):
        return self.__name

    def set_name(self, values):
        self.__name = values

    def menu(self):
        user_input = input("""
welcome to my Chatbook  !! How  would you like to proceed 
1.press 1 to sinup
2.press 2 to signig 
3.press 3 to write post 
4.press 4 to message a friend 
5.press any other key exit     

--> """)

        # This like normal project i am Done ML AND DL AND RAG AND langchain and multiegents but still wrok on my oops

        if user_input == "1":
            self.signup()

        elif user_input == "2":
            self.signig()

        elif user_input == "3":
            self.my_post()
            pass

        elif user_input == "4":
            self.send_messges()

        else:
            exit()

    def signup(self):
        email = input("Enter Your Email hare -> ")
        pwd = input("Setup your password hare -> ")
        self.user_name = email
        self.password = pwd
        print("\n")
        # this first loggic to used to user come first time come your page and try agial New Account setup

        print("You Have signed up Successfully")
        print("\n")
        self.menu()

    def signig(self):
        if self.user_name == "" and self.password == "":
            print("Please signup first by pressing 1 in the main menu ")
        else:
            uname = input("Enter the your Email/user-name hare -> ")
            pwd = input("Enter  your password hare -> ")
            # This allready Account

            if self.user_name == uname and self.password == pwd:
                print("You Have Sinned in Welcome your Account ")

                self.loggin = True
            else:
                print("Please Input correct Credentials.... ")
        print("\n")
        self.menu()

    def my_post(self):
        if self.loggin == True:
            txt = input("Enter your message hare --> ")
            print(f"Following content has been posted {txt}")
        else:
            print("You Need to loggin first to post sumthing ")
            self.menu()

    def send_messges(self):
        if self.loggin == True:
            txt = input("Enter your message hare --> ")
            friend = input("Whom to Send the mesg -> ")
            print("your message has been frnd ")
        else:
            print("You Need to loggin first to post sumthing ")
        print("\n")
        self.menu()


# user1 = chartbook()
5
