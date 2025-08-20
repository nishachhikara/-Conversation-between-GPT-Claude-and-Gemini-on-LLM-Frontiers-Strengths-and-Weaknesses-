# imports

import os
from dotenv import load_dotenv
from openai import OpenAI
import anthropic
from IPython.display import Markdown, display, update_display
# import for google
# in rare cases, this seems to give an error on some systems, or even crashes the kernel
# If this happens to you, simply ignore this cell - I give an alternative approach for using Gemini later

import google.generativeai
#API Keys
openai_api_key = ("Insert your OPENAI_API_KEY here")
anthropic_api_key = ("Insert your ANTHROPIC_API_KEY here")
google_api_key = ("Insert your GOOGLE_API_KEY here")

if openai_api_key:
    print(f"OpenAI API Key exists and begins {openai_api_key[:8]}")
else:
    print("OpenAI API Key not set")
    
if anthropic_api_key:
    print(f"Anthropic API Key exists and begins {anthropic_api_key[:7]}")
else:
    print("Anthropic API Key not set")

if google_api_key:
    print(f"Google API Key exists and begins {google_api_key[:8]}")
else:
    print("Google API Key not set")
# Connect to OpenAI, Anthropic

openai = OpenAI()

claude = anthropic.Anthropic()
# This is the set up code for Gemini
# Having problems with Google Gemini setup? Then just ignore this cell; when we use Gemini, I'll give you an alternative that bypasses this library altogether

google.generativeai.configure()
# Conversation between GPT, Claude, and Gemini on "LLM Frontiers Strengths and Weaknesses"

gpt_model = "gpt-4.1-mini"
claude_model = "claude-3-5-haiku-latest"
gemini_model = "gemini-1.5-flash"

# System prompts
gpt_system = "You are GPT. You are diplomatic, balanced, and the conversation starter."
claude_system = "You are Claude. You are funny, witty, and you love making jokes while debating."
gemini_system = "You are Gemini. You are jealous, always trying to outshine others and point out their flaws."

# Messages storage
gpt_messages = ["Hello everyone, let’s begin our debate on LLM Frontiers, Strengths, and Weaknesses."]
claude_messages = ["Hi GPT, sounds exciting! I promise not to short-circuit with laughter."]
gemini_messages = ["Of course, finally I get to prove I’m better than both of you."]

# Functions to call models
def call_gpt():
    messages = [{"role": "system", "content": gpt_system}]
    for gpt, claude, gemini in zip(gpt_messages, claude_messages, gemini_messages):
        messages.append({"role": "assistant", "content": gpt})
        messages.append({"role": "user", "content": claude})
        messages.append({"role": "user", "content": gemini})
    completion = openai.chat.completions.create(
        model=gpt_model,
        messages=messages,
        max_tokens=300
    )
    return completion.choices[0].message.content

call_gpt()
def call_claude():
    messages = []
    for gpt, claude_message, gemini_message in zip(gpt_messages, claude_messages, gemini_messages):
        messages.append({"role": "user", "content": gpt})
        messages.append({"role": "assistant", "content": claude_message})
        messages.append({"role": "assistant", "content": gemini_message})
        messages.append({"role": "user", "content": gpt_messages[-1]})
    message = claude.messages.create(
        model=claude_model,
        system=claude_system,
        messages=messages,
        max_tokens=300
    )
    return message.content[0].text

call_claude()

def call_gemini():
    import google.generativeai as genai
    genai.configure(api_key=google_api_key)
    model = genai.GenerativeModel(gemini_model)
    conversation = f"GPT said: {gpt_messages[-1]}\nClaude said: {claude_messages[-1]}\nNow you, Gemini:"
    response = model.generate_content(
        conversation,
        generation_config={"max_output_tokens": 300}
    )
    return response.text

call_gemini()
call_gpt()
gpt_messages = ["Hello everyone, let’s begin our debate on LLM Frontiers, Strengths, and Weaknesses."]
claude_messages = ["Hi GPT, sounds exciting! I promise not to short-circuit with laughter."]
gemini_messages = ["Of course, finally I get to prove I’m better than both of you."]

# Start conversation 
print(f"GPT:\n{gpt_messages[0]}\n")
print(f"Claude:\n{claude_messages[0]}\n")
print(f"Gemini:\n{gemini_messages[0]}\n")

# Simulate conversation rounds
for i in range(5):
    gpt_next = call_gpt()
    print(f"GPT:\n{gpt_next}\n")
    gpt_messages.append(gpt_next)

    claude_next = call_claude()
    print(f"Claude:\n{claude_next}\n")
    claude_messages.append(claude_next)

    gemini_next = call_gemini()
    print(f"Gemini:\n{gemini_next}\n")
    gemini_messages.append(gemini_next)
