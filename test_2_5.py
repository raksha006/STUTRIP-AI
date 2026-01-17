
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
else:
    genai.configure(api_key=api_key)
    models_to_test = ['models/gemini-2.5-flash', 'models/gemini-2.0-flash', 'models/gemini-1.5-flash', 'models/gemini-1.5-flash-latest']
    
    for model_name in models_to_test:
        print(f"\n--- Testing {model_name} ---")
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content("Hello, say '2.5 works' if you are 2.5 flash.")
            print(f"Success! Response: {response.text}")
        except Exception as e:
            print(f"Error with {model_name}: {e}")
