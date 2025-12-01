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

    ammount = input("How many questions do you want in your quiz?: ")
    

    if ammount == 'quit'.lower().strip():
        exit()
    if ammount.isdigit():
        ammount = int(ammount)

    num_questions = ammount
        

    for num in range(1, num_questions + 1):
            
        question = input(f"What is Qustion {num}?: ").lower().strip()
        if question == 'quit'.lower().strip():
            exit()

        answer = input(f"what is Answer {num}?: ").lower().strip()
        if answer == 'quit'.lower().strip():
            exit()

        questions.append(question)
        answers[question] = answer

    break 

print ("Get ready to play the game!!!")


# -----------ACTUAL GAME----------------


players2 = {}

while quiz_game_condition == False:

    Rules= "1.When entering a name only use letters \n 2.To exit type 'Quit' at any time :) "
    print(Rules)

    name = input(f"What is your name player?: ").lower().strip()
    if name == 'quit'.lower().strip():
        exit()
    if not name.strip():
        print("Please enter a name")
    if name.isdigit():
        print("Please enter a name not a number:)")
    else:
        print(f"Welcome to the quiz {name}!")

    new_player_shuffle = questions.copy()
    random.shuffle(new_player_shuffle)
    score = 0

    for question in new_player_shuffle:
            player_answer = input(question + ": ").lower().strip()

            if player_answer.lower().strip()== 'quit'.lower().strip():
                exit()
            if player_answer.lower().strip() == answers[question].lower().strip():
                print("Correct!")
                score += 1
            else:
                print("Incorrect :((. The correct answer was: ", answers[question])

    players2[name] = score 
    
    play_again = input("Is there another player? (yes/no): ")
    if play_again == "no" or play_again == "quit":
        break

total_score = 0 
number_of_players = len(players2)

    
for name in players2:
    total_score = players2[name] + total_score
average = total_score/number_of_players
print(f"The average score of this group was {average}, congrats team!")

for name in players2:
    player_score = players2[name]
    percentage = player_score/num_questions * 100 
    print(f"{name} your percentage was {percentage}% ")

highest_score = -1
winner_name = ''

for name in players2:
    if player_score >= highest_score:
        highest_score = players2[name]
        winner_name = name
    print (f"The Highest score goes to {winner_name} with {highest_score} points!")

def leaderboard():
    for name in players2:
        print(f"{name}: {players2[name]}")
    
leaderboard_scores = leaderboard
print(leaderboard_scores)
    













