

import random

# ----------SET UP------------------------

questions = set()      
answers = {}        

num_questions = 0
quiz_setup_condition = True 
quiz_game_condition = False

def normalize(text):
    return " ".join(sorted(text.lower().strip().replace(",", "").split()))

while True:
    print("\n1) Create your own quiz?")
    print("2) Use a premade quiz? (Topic = Flags)")
    options = input("Choose an option (1/2): ").strip().lower()

    if options == "1":
        use_premade = False
        break
    elif options == "2":
        use_premade = True
        break
    elif options == 'quit':
        exit()
    else:
        print("Please pic 1 or 2!")


while quiz_setup_condition == True: 

    

    if use_premade:
        questions = {"What are the colors of the flag of Japan?",
                     "Which animal appears on the flag of Mexico?",
                     "How many stripes are on the flag of the United States?",
                     "What are the colors of the flag of Kazakhstan?",
                     "Which tree appears on the flag of Lebanon?",
                     "Which country’s flag is all red with a yellow star in the middle?",
                     "What are the colors of the flag of Germany?",
                     "What shape is featured in the center of Morocco’s flag?",
                     "Which country’s flag is a white cross on a red background?",
                     "What animal is featured on the flag of Bhutan?",
                     }
        answers = {
                    "What are the colors of the flag of Japan?": "white and red",
                    "Which animal appears on the flag of Mexico?": "eagle",
                    "How many stripes are on the flag of the United States?": "13",
                    "What are the colors of the flag of Kazakhstan?": "blue and yellow",
                    "Which tree appears on the flag of Lebanon?": "cedar",
                    "Which country’s flag is all red with a yellow star in the middle?": "vietnam",
                    "What are the colors of the flag of Germany?": "black red and  yellow",
                    "What shape is featured in the center of Morocco’s flag?": "green star",
                    "Which country’s flag is a white cross on a red background?": "switzerland",
                    "What animal is featured on the flag of Bhutan?": "dragon"
                    }
        num_questions = len(questions)
        break
    

    ammount = input("How many questions do you want in your quiz?: ")
    

    if ammount == 'quit'.lower().strip():
        exit()
    elif ammount == "0":
        print("Must be more than 0 questions!")
        continue 
    elif ammount <= "0":
        print("Must be more than 0 questions!")
        continue 
    elif not ammount.isdigit():
        print("Amount must be a number. Please retry")
        continue
    if ammount.isdigit():
        ammount = int(ammount)
    

    num_questions = ammount
    
    for num in range(1, num_questions + 1):    
            while True:
                question = input(f"What is Qustion {num}?: ").lower().strip()
                if question == 'quit'.lower().strip():
                    exit()
                elif question in questions:
                    print("Question can't be the same: Please enter a valid question :)")
                    continue
                elif question.strip() == "":
                    print("Question can't be blank: Please enter a valid question :)")
                    continue 
                questions.add(question)
                break 

            while True: 
                answer = input(f"what is Answer {num}?: ").lower().strip()
                if answer == 'quit'.lower().strip():
                    exit()
                elif answer.strip() ==  "":
                    print("Answer can't be blank: Please enter a valid answer :)")
                    continue
                answers[question] = answer
                break 

        
    break 

print ("Get ready to play the game!!!")


# -----------ACTUAL GAME----------------


players2 = {}
Rules= "\n 1.To exit type 'Quit' at any time :) "
print(Rules)

while quiz_game_condition == False:

    name = input(f"\n What is your name?: ").lower().strip()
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
    elif name in players2:
        print("Name can't be the same: Please enter a valid name :)")
        continue
    else:
        print(f"\n Welcome to the quiz {name}!")
       

    new_player_shuffle = list(questions)
    random.shuffle(new_player_shuffle)
    score = 0

    for question in new_player_shuffle:
            player_answer = input(question + ": ").lower().strip()

            if player_answer.lower().strip()== 'quit'.lower().strip():
                exit()
            elif normalize(player_answer) == normalize(answers[question]):
                print("Correct!")
                score += 1
            elif player_answer.strip() == " ":
               continue
            else:
                print("Incorrect :((. The correct answer was: ", answers[question])

    players2[name] = score 
    print(f"Your score is: {players2[name]}")

    while True:
        play_again = input("Is there another player? (yes/no): ").lower().strip()
        if play_again == "no":
            quiz_game_condition = True 
            break 
        elif play_again == "quit":
            exit()
        elif play_again == "yes":
            break
        else: 
            print("Please give valid response (yes/no) :)")
            continue
   
    
#  --------- SCORES ------------

def scores_overall():

    total_score = 0
    number_of_players = len(players2)
    if number_of_players == 0:
        print("No players played. Cannot calculate scores.")
        return
    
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














