# plan for the quiz 

#  3/2 loops for the whole game 

#  print out the rules for the set up 
# questions format 
# numbers qwhite space rejected 
# quit function 


# loop 1: quiz set up 
# asks the user how many questions 
# next asks what the questions and answers are 

# print prepare for the game 

# loop 2: quiz running 

# how many people are going to play 

# then use that number foor the loop 

# ask name one 

# loop through questions and answers 

# give player score 
# store answers and score / user in two arrays / player stored in player questions and answers 
# then ask does next player want to play 
# loop back to beigning 
# give player score 
# ask next player again 
# if no 
# print leader board 
# print average score 
# print highests score winner 



import random

# ----------SET UP------------------------



questions = []      
answers = {}        
num_questions = 0
quiz_setup_condition = True 
quiz_game_condition = False 

while quiz_setup_condition == True: 
        
        def flag_auiz_premade():

            quiz_questions = [
            { "What are the colors of the flag of Japan?": "white and red"},
            { "Which animal appears on the flag of Mexico?": "eagle"},
            { "How many stripes are on the flag of the United States?": "13"},
            { "What are the colors of the flag of Kazakhstan?": "blue and yellow"},
            { "Which tree appears on the flag of Lebanon?": "cedar"},
            { "Which country’s flag is all red with a yellow star in the middle?": "vietnam"},
            { "What are the colors of the flag of Germany?": "black, red, yellow"},
            { "What shape is featured in the center of Morocco’s flag?": "green star"},
            { "Which country’s flag is a white cross on a red background?": "switzerland"},
            { "What animal is featured on the flag of Bhutan?": "dragon"}
            ]
            return quiz_questions 


        def custom_quiz():

            ammount = input("How many questions do you want in your quiz?: ")
            
            if ammount == 'quit'.lower().strip():
                exit()
            elif ammount == "0":
                print("Must be more than 0 questions!")
                continue 
            elif ammount <= "0":
                print("Must be more than 0 questions!")
                continue 
            if ammount.isdigit():
                ammount = int(ammount)

            num_questions = ammount
                
            for num in range(1, num_questions + 1):    
                    while True:

                                
                        question = input(f"What is Qustion {num}?: ").lower().strip()
                        if question == 'quit'.lower().strip():
                            exit()
                        elif question.strip() == "":
                            print("Question can't be blank: Please enter a valid question :)")
                            continue 
                        else: 
                            break 
                    while True: 

                        answer = input(f"what is Answer {num}?: ").lower().strip()
                        if answer == 'quit'.lower().strip():
                            exit()
                        elif answer.strip() ==  "":
                            print("Answer can't be blank: Please enter a valid answer :)")
                            continue
                        else: 
                            break 
            return custom_quiz
        
        options = input("A. Make your own quiz! \n B. Play pre-made flag quiz!").strip().lower()

        if options == "b":
            quiz_choice = flag_auiz_premade()
        elif options == "a":
            quiz_choice = custom_quiz()
        elif options == 'quit':
            exit()
        else:
            print("Please pic a or b!")

        

        for item in quiz_choice:
            questions.append(item["question"])
            answers[item["question"]] = item["answer"]

                    
        break 

print ("Get ready to play the game!!!")


# -----------ACTUAL GAME----------------


players2 = {}

while quiz_game_condition == False:

    Rules= "\n 1.To exit type 'Quit' at any time :) "
    print(Rules)

    name = input(f"\n What is your name player?: ").lower().strip()
    if name == 'quit'.lower().strip():
        exit()
    elif not name.strip():
        print("Please enter a name")
        continue
    elif name.isdigit():
        print("Please enter a name not a number:)")
        continue
    elif any(char.isdigit() for char in name):
        print("Names cannot contain numbers sorry ://")
        continue
    else:
        print(f"\n Welcome to the quiz {name}!")

    new_player_shuffle = questions.copy()
    random.shuffle(new_player_shuffle)
    score = 0

    for question in new_player_shuffle:
            player_answer = input(question + ": ").lower().strip()

            if player_answer.lower().strip()== 'quit'.lower().strip():
                exit()
            elif player_answer.lower().strip() == answers[question].lower().strip():
                print("Correct!")
                score += 1
            elif player_answer.strip() == " ":
               continue
            else:
                print("Incorrect :((. The correct answer was: ", answers[question])

    players2[name] = score 
    print(f"Your score is: {players2[name]}")

    
    play_again = input("Is there another player? (yes/no): ").lower().strip()
    if play_again == "no":
        break 
    elif play_again == "quit":
        break
    elif play_again == "yes":
        continue
    else: 
        print("Please give valid response (yes/no) :)")
        continue 

    break 
    

def scores_overall():
    total_score = 0 
    number_of_players = len(players2)

            
    for name in players2:
        total_score = players2[name] + total_score
    average = total_score/number_of_players
    print(f"The average score of this group was {average}, congrats team!")

    for name in players2:
        player_score = players2[name]
        percentage = player_score/num_questions * 100 
        print(f"{name} your score was {player_score}/{num_questions}({percentage}%) ")


    highest_score = -1
    winner_name = []
    winner_string = " and ".join(winner_name)

    for name in players2:
        scores_names = players2[name]
        if scores_names > highest_score:
            highest_score= scores_names
            winner_name = [name]
        elif scores_names == highest_score:
            winner_name.append(name)

    winner_string = " and ".join(winner_name)
    if len(winner_name) == 1:
        print(f"The winner is {winner_string} with {highest_score} points!!")
    else:
        print(f"It's a draw!! The winners are {winner_string} with {highest_score} points!!")


scores_overall()














