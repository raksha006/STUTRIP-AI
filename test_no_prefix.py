
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
else:
    genai.configure(api_key=api_key)
    # Testing without 'models/' prefix
    models_to_test = ['gemini-1.5-flash', 'gemini-1.5-pro', 'gemini-pro', 'gemini-1.5-flash-latest']
    
    for model_name in models_to_test:
        print(f"\n--- Testing {model_name} ---")
        try:
            model = genai.GenerativeModel(model_name)
            response = model.generate_content("ping", request_options={"timeout": 15})
            print(f"Success! Response: {response.text}")
        except Exception as e:
            print(f"Error with {model_name}: {e}")
