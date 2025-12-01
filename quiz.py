#  quiz set up 
#list of question names 
# which contains sting input 
# they key values pairs go into empty dictionaries 
# 


# class QuizPerson:
#     def __init__(self, questions_dict):
#         self.questions = questions_dict
#         self.scores = {}  


# Fix how you store questions in a list and answers in a dictionary.
# Fix how the quiz checks a player's answer using the answers dictionary.
# Add the ability to enter multiple players and save each player's score.
# Add a loop that keeps letting new players take the quiz until the user says stop.
# Print all players’ names and scores when everyone has finished.
# Calculate and print the highest score and the average score in a final summary.

import random


class Quiz():



    def __init__(self):
        self.questions = []      
        self.answers = {}        
        self.num_questions = 0
        self.quiz_setup_condition = True 
        self.quiz_game_condition = False 
    

    def get_number_of_questions(self):
        self.ammount = int(input("How many questions do you want in your quiz?: "))#u need to check input types, aka ask again if not number
        self.num_questions = self.ammount 

    def input_questions(self):

        for num in range(1, self.num_questions + 1):
            questions = input(f"What is Qustion{num}?: ").lower().strip()
            answers = input(f"what is Answer{num}?: ").lower().strip()

            self.questions.append(questions)
            self.answers[questions] = answers
            

    # save user names into a list / dictionary player1 : emelye , player 2: guy, ect



    def __init__(self, questions, answers):
        self.questions = questions
        self.answers = answers
        self.players = {} 

    
    def is_number(value):
        try:
            float(value)
            return True
        except ValueError:
            return False
        

    def run_quiz_for_one_player(self):
        new_player_shuffle = self.questions.copy()
        random.shuffle(new_player_shuffle)
        score = 0
        print("When entering a name only use letters please :) \n To exit type 'Quit' at any time :)")
        name = input("What is your name?: ").lower().strip()
        while name 
        if not name.strip():
            print("Please enter a name")
        elif self.is_number(name):
            print("Please enter a name not a number:)")
        else:
            print(f"Welcome to the quiz {name}!")


        for question in new_player_shuffle:
            player_answer = input(question + ": ").lower().strip()
            if player_answer.lower().strip() == self.answers[question].lower().strip():
                print("Correct!")
                score += 1
            else:
                print("Incorrect :((. The correct answer was: ", self.answers[question])
        self.players[name] = score 

        
    
    def multiple_players(self):  

        while True:
            self.run_quiz_for_one_player()
            response = input("Is there another player? (yes/no): ")
            if response == 'yes':
                self.run_quiz_for_one_player()
            else:
                print(f"Well done everyone! The scores on the doors are: {self.players}")
                break 
                

            
#  need to create a loop for quir
# make a varoabel input 


    # print average score 
    # print highest score 
    # add in error cases 
    # pyt leader board into diff format 

    



quiz = QuizRunner([], {})
quiz.get_number_of_questions()
quiz.input_questions()
quiz.run_quiz_for_one_player()
quiz.multiple_players()





   players = input("How many players do you want in your quiz?: ")
    if players == 'quit'.lower().strip():
        exit()
    if not players.isdigit():
        print("Please enter a number for players.")
    num_players = int(players)
    print("When entering a name only use letters please :) \n To exit type 'Quit' at any time :)")

    for player in range(1, int(num_players) + 1):