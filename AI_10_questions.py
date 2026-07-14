# paste your OpenAI API key here
OPENAI_API_KEY = "API_KEY_HERE"

import random
from openai import OpenAI

client = OpenAI(api_key=OPENAI_API_KEY)
NUM_QUESTIONS = 10

WORD_BANK = {
    "Person": [Albert Einstein", "Marie Curie", "Nikola Tesla", "Susan B. Anthony", "William Shakespeare"],
    "Place": ["PAris", "New York", "Mount Everest", "MArs", "Tokyo"],
    "Thing": ["Bicycle", "Laptop", "Hammer", "Smartphone", "Backpack"],
    "Food" ["Pizza", "Ice Cream", "Apple", "Hamburger", "Sushi"],
    "Landmarks": ["Statue of Liberty", "Niagara Falls", "Mount Fuji", "Big Ben", "Great Wall of Chine"]
}
def ai_text(prompt):
 response = client.responses.create(
       model="gpt-4o-mini",
       input=prompt
   )
   return response.output_text.strip()





def choose_category():
   categories = list(WORD_BANK.keys())

   print("\nChoose a category:")
   for i, cat in enumerate(categories, 1):
       print(f"{i}. {cat}")

       while True:
           try:
               choice = int(input("Category number: "))
               if 1 <= choice <= len(categories):
                   return categories[choice - 1]
               print("Pick a valid number.")
           except ValueError:
               print("Please type a number.")

# answer_yes_no
    prompt = (
       "You are playing 10 Questions.\n\n"
       f"Category: {category}\n"
       f"Secret answer: {secret_answer}\n\n"
       "The player asks a yes/no question.\n"
       "Respond with ONLY one word: Yes, No, or Sometimes.\n"
       "Do not explain.\n\n"
       f"Question: {question}"
   )

   response = ai_text(prompt).lower()

   if response.startswith("yes"):
       return "Yes"
   elif response.startswith("no"):
       return "No"
   elif response.startswith("sometimes"):
       return "Sometimes"

else:
return "Sometimes"

def play_game():
    print("\n10 QUESTIONS GAME")


print("Ask yes/no questions to guess the secret answer.")
print("You get", NUM_QUESTIONS, "questions.\n")

category = choose_category()
secret_answer = random.choice(WORD_BANK[category])

for turn in range(NUM_QUESTIONS):
    question = input("\nQuestion " + str(turn + 1) + ": ").strip()


    answer = answer_yes_no(category, secret_answer, question)
    print("AI:", answer)


    guess = input("Your guess: ").strip()
    if guess.lower() == secret_answer.lower():
        print("\nCorrect! You win.")
        return


    print("\nOut of questions.")
    print("The answer was:", secret_answer)



    play_game()