
GEMINI_API_KEY='AIzaSyAhAJQ3vuRspJyx8fzhVbylbekkQEJJXA8'

import os
import argparse
from dotenv import load_dotenv
from google import genai

load_dotenv()

parser = argparse.ArgumentParser(description="Gemini CLI Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=args.user_prompt
)

if args.verbose:
    usage = response.usage_metadata
    print("Prompt tokens:", usage.prompt_token_count)
    print("Response tokens:", usage.candidates_token_count)
    print("Total tokens:", usage.total_token_count)
    print()

print("Response text:\n")
print(response.text)
