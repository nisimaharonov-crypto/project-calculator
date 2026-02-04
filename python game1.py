import random
from operator import index


def generate_code(length, max_digit):
    import random

    def generate_code(length, max_digit):
        code = []# רשימה להכיל את הקוד
        for _ in range(length):
            #הגרלת המספר מ1 עד המספר המקסימאלי
            num = random.randint(1, max_digit)
            code.append(num)#הוספת מספר לרשימה

        return code
    my_secret_code = generate_code(4, 6)

    print(f"הקוד הסודי שיצא הוא: {my_secret_code}")



def get_guess(length):
    gess=input(" input code of 4 nums")


def check_exact_matches(code, guess):
    for num in code:
        for char in guess:
            if num == char:
                print(print("\u25CB") )
            elif index(num)==index(char):(
                print(print("\u25CF")))
            else:
                print(print("tray agen"))


def check_color_matches(code, guess):
 for num in code:
     for char in guess:
         if num[0] == char[0] and num[1] == char[1] and num[2] == char[2]and num[3] == char[3]:
             print("game over you win")

"""def display_feedback(blacks, whites):

def update_score(attempts):

def display_history(guesses, feedbacks):


def check_win(blacks, code_length):"""
