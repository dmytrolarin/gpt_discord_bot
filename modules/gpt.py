"""
Module for working with the OpenAI API.

This file contains the bot's interaction logic with OpenAI servers, allowing
the bot to generate responses using ChatGPT.
"""

from openai import AsyncOpenAI
from dotenv import load_dotenv
import os

# Load the contents of the ".env" file
load_dotenv()
# Get the secret key from the .env file that provides access to the OpenAI API
OPENAI_SECRET_KEY = os.getenv('OPENAI_SECRET_KEY')
# Client object for interacting with the OpenAI API
client_openai = AsyncOpenAI(
  api_key=OPENAI_SECRET_KEY
)

async def get_response_from_chatgpt(question):
  '''Sends a request to OpenAI servers to get a ChatGPT-generated response.'''

  # Response object that stores the reply from ChatGPT
  response = await client_openai.chat.completions.create(
      model="gpt-4o-mini", # GPT model used to process the question
      messages=[{
          "role": "user", # Indicate that the message comes from the user
          "content": question # Question text
      }]
  )
  # Return the response text
  return response.choices[0].message.content

