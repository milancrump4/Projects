# paste your OpenAI API key here
OPENAI_API_KEY = "PASTE API KEY IN THESE QUOTES"

from rpg_arena import *
from openai import OpenAI


def get_choice(prompt, valid choices):
    while True:
        try:
            choice = int(input(prompt))
            if choice in valid_choices:
                return choice
            print(f"Choose one of:{valid_choices}")
        except ValueError:
            print("Please type a number.")


def ai_generate_text(prompt):
    client = OpenAI(api_key)=OPENAI_API_KEY)

    response + client.responses.create(
        model="pt-40-mini",
        input=prompt
    )

        return response.output_text.strip()


def ai_make_puzzle_text(scene):
    return ai_generate_text(prompt)


 def ai_make_puzzle_text(scene):
     return ai_generate_text(
         "Create a short,funny, puzzle for a text adventure.\n"
         "f"Scene: {scene}\n
         "Give the puzzle and three answer choices labeled 1,2, and 3.\n"
         "Do not include the correct answer.\n"
         "Keep it to 3-6 lines total."
     )


     def ai_judge_answer(puzzle_text, player_answer):
         verdict = ai_generate_text(
             "You are judging whether the player's answer solves the puzzle.\n"
             "Be fair and consistent.\n"
             "Reply with one word: CORRECT or WRONG.\n\n"
             f"PUZZLE:\n{puzzle_text}\n\n"
             f"PLAYER ANSWER:\n{player_answer}"
         ).strip().upper()

     return verdict == "CORRECT"

















