
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)


"""
# Load environment variables from .env file
load_dotenv()

# Load API key from environment

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Creates a connection to OpenAI's servers 

print("OpenAI client initialized successfully")

# Make your first llm call
# response = client.chat.completions.create(
#     model="gpt-3.5-turbo",
#     messages=[{"role": "user", "content": "Write a haiku about programming"}],
# )

# Make your first LLM call
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Say hello in 3 different languages"}],
)

# Print the ENTIRE response object
print("\n=== FULL RESPONSE OBJECT ===")
print(response)
print("============================\n")

# Extract just the text
answer = response.choices[0].message.content
print("=== JUST THE TEXT ===")
print(answer)
print("=====================\n")

# Print specific metadata
print("=== METADATA ===")
print(f"Model used: {response.model}")
print(f"Tokens used: {response.usage.total_tokens}")
print(f"Prompt tokens: {response.usage.prompt_tokens}")
print(f"Completion tokens: {response.usage.completion_tokens}")
print("================\n")

response1 = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "My name is Vignesh"},
        {"role": "assistant", "content": "Nice to meet you, Vignesh!"},
        {"role": "user", "content": "What is my name ? "},
    ],
)

print(response1.choices[0].message.content)

# client.chat.completions.create() -->

# This sends a requests to OpenAI's servers
# Hey OpenAI , I need you to complete a chat for me


# model="gpt-3.5-turbo"
# Tells which llm to use 



# messages=[....]
# The conversation history 
# Its a list because you can send multiple messages
# Each message has a role and content


# {"role": "user", "content": "..."}
# role: Who is speaking 
# User = You (The human)
# Assistant = the LLM
# System = Instructions for the LLM (we'll learn this later)


# Extract the response text
# answer = response.choices[0].message.content

# The response object looks like this 
# {
#     "choices": [
#         {
#             "message": {
#                 "role": "assistant",
#                 "content": "Hello (English)\nHola (Spanish)\nBonjour (French)"
#             }
#         }
#     ]
# }
# response.choices = List of possible responses
# response.choices[0] = the first and usally only response
# .message = the message object
# .content = the actual text


# print("****LLM Response****")
# print(answer)
# print("================\n")



"""

print("Chatbot started! Type quit to exit.\n")

# This list stores the entire conversation
messages = []

while True:
    # Get user input

    user_input = input("You: ")

    # Check if user waits to quit
    if user_input.lower() == 'quit':
        print("Goodbye!")
        break

    # Add user message to conversation history 
    messages.append({"role": "user", "content": user_input})

    # Get response from LLM
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )

    # Extract LLM's reply
    assistant_reply = response.choices[0].message.content

    # Add LLM's reply to conversation history
    messages.append({"role": "assistant", "content": assistant_reply})

    # Print LLM's reply
    print(f"Bot: {assistant_reply}\n")