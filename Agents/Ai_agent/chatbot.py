GEMINI_API_KEY='AIzaSyB3HpGXvMwesy5VgnXhAnB52D_zp385Mm8' 


import os 
from dotenv import load_dotenv

load_dotenv()
api_key=os.environ.get("GEMINI_API_KEY")

from google import genai

client =genai.Client(api_key=api_key)



response = client.models.generate_content(
    model='gemini-2.5-flash', contents='Why is the sky blue?'
)
print(response.text)
