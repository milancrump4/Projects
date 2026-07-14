# The following program creates an AI that generates 5 emojis representing a randomly selected movie for a game of charades.
from openai import OpenAI

client = OpenAI(
    api_key = "Add your API key here"
)

# prompt = f"""
You are a game master that generates emoji charades.


Generate exactly 5 emojis representign the movie title: {movie}


Do not include any words. Only emojis
"""

response = client.responses.create(
   model="gpt-40-mini",
   input=prompt
)

emojis = response.output_text
print(emojis)
