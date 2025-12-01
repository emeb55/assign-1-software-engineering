# ask user name 
#  run through 10 questions 
#  keep running score of correct questions 
#  print score and percentage 
#  prompt aother user to play
# if yes repeat from begining 
#  once users finished :
# give name of highest score and other scores in order 
#  average scores of all users 
# EXTRAAA
# user can input however many questions they want 
# questions given in random order each time 
#  show questions that or correct and those that are in correct
#  give answers for incorrect questions 

def __main__ ():


    def user (name):
        name = input("Player 1 what is your name?: ")
        print(" Welcome" + name)
    
    
    

    question_1 = input("What are the colors of the flag of Japan?: ").strip.lower
    if answer_1 = "White and Red":
        print(f"Correct! Your score is {score}! Keep Going")
    else:
        print("Sorry, The answer is 'White and Red'! Better Luck next time!" )

    question_2 = input("Which animal appears on the flag of Mexico?: ").strip.lower
    if answer_2 = "Eagle":
        print(f"Correct! Your score is {score}! ")
    else: 
        print("Oh No! the answer is Eagle! Try again!")

    question_3 = input("How many stripes are on the flag of the United States?: ").strip.lower
    if answer_3 = "13":
        print(f"Well Done! Your score is {score}")

    question_4 = input("What are the colors of the flag of Kazakhstan?: ").strip.lower
    answer_4 = "Blue and Yellow"

    question_5 = input("Which tree appears on the flag of Lebanon?: ").strip.lower
    answer_5 = "Cedar"

    question_6 = input("Which country’s flag is all red with a yellow star in the middle?: ").strip.lower
    answer_6 = "Vietnam"

    question_7 = input("What are the colors of the flag of Germany?: ").strip.lower
    answer_7 = "Black, Red, Yellow"

    question_8 = input("What shape is featured in the center of Morocco’s flag?: ").strip.lower
    answer_8 = "Green Star "

    question_9 = input("Which country’s flag is a white cross on a red background?: ").strip.lower
    answer_9 = "Switzerland"

    question_10 = input("What animal is featured on the flag of Bhutan?: ").strip.lower
    answer_10 = "Dragon"

    
    def counter():

        counter = 0 

        if question_1 == answer_1.lower:
            counter = + 1
        else:
            counter = + 0 

        if question_2 == answer_2.lower:
            counter = + 1
        else:
            counter = + 0 
        
        if question_3 == answer_3.lower:
            counter = + 1
        else:
            counter = + 0 

        if question_4 == answer_4.lower:
            counter = + 1
        else:
            counter = + 0 

        if question_5 == answer_5.lower:
            counter = + 1
        else:
            counter = + 0 

        if question_6 == answer_6.lower:
            counter = + 1
        else:
            counter = + 0 

        if question_7 == answer_7.lower:
            counter = + 1
        else:
            counter = + 0 

        if question_8 == answer_8.lower:
            counter = + 1
        else:
            counter = + 0 

        if question_9 == answer_9.lower:
            counter = + 1
        else:
            counter = + 0 

        if question_10 == answer_10.lower:
            counter = + 1
        else:
            counter = + 0 
        

score = counter() 
print( score )

    
__main__