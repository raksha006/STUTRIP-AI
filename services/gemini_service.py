# Gemini API Service for StuTrip AI
import os
import time
import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Available models in order of preference (verified from list_models)
GEMINI_MODELS = [
    'models/gemini-2.5-flash',
    'models/gemini-2.0-flash',
    'models/gemini-1.5-flash',
    'models/gemini-flash-lite-latest',
    'models/gemini-pro-latest'
]


class GeminiService:
    """Service class for interacting with Gemini API"""
    
    def __init__(self, api_key=None):
        """Initialize Gemini service with API key"""
        self.api_key = api_key or os.getenv('GEMINI_API_KEY')
        self.model = None
        self.model_name = None
        self._initialized = False
        
    def initialize(self):
        """Initialize the Gemini model with fallback options"""
        if not self.api_key:
            raise ValueError("Gemini API key is required. Please add GEMINI_API_KEY to your .env file.")
        
        try:
            import google.generativeai as genai
            genai.configure(api_key=self.api_key)
            
            print(f"DEBUG: Starting Gemini initialization with key ending in ...{self.api_key[-4:]}")
            
            # Try each model until one works
            last_error = None
            for model_name in GEMINI_MODELS:
                print(f"DEBUG: Attempting to use model: {model_name}")
                try:
                    # Just set the model, don't ping yet to save quota
                    self.model = genai.GenerativeModel(model_name)
                    self.model_name = model_name
                    self._initialized = True
                    print(f"DEBUG: Successfully initialized model: {model_name}")
                    return True
                except Exception as e:
                    print(f"DEBUG: Error with {model_name}: {str(e)}")
                    last_error = e
                    continue
            
            if last_error:
                error_msg = f"All Gemini models failed to initialize. Last error: {str(last_error)}"
                print(f"DEBUG: {error_msg}")
                raise Exception(error_msg)
                
        except Exception as e:
            print(f"DEBUG: Critical initialization error: {str(e)}")
            raise Exception(f"Failed to initialize Gemini: {str(e)}")
    
    def is_initialized(self):
        """Check if service is initialized"""
        return self._initialized and self.model is not None
    
    def generate_content(self, prompt, temperature=0.7, max_retries=3):
        """Generate content using Gemini API with retry logic"""
        if not self.is_initialized():
            self.initialize()
        
        import google.generativeai as genai
        
        generation_config = {
            "temperature": temperature,
            "top_p": 0.95,
            "top_k": 40,
            "max_output_tokens": 8192,
        }
        
        last_error = None
        
        # Try with current model first
        for attempt in range(max_retries):
            try:
                response = self.model.generate_content(
                    prompt,
                    generation_config=generation_config
                )
                return response.text
            except Exception as e:
                error_str = str(e)
                last_error = e
                
                print(f"DEBUG: Generation failed with {self.model_name}: {error_str}")
                
                # If quota exceeded, try next model in the list
                if '429' in error_str or 'quota' in error_str.lower():
                    print(f"DEBUG: Quota exceeded for {self.model_name}, searching for fallback...")
                    for model_name in GEMINI_MODELS:
                        if model_name != self.model_name:
                            try:
                                print(f"DEBUG: Falling back to {model_name}...")
                                temp_model = genai.GenerativeModel(model_name)
                                response = temp_model.generate_content(
                                    prompt,
                                    generation_config=generation_config
                                )
                                # If successful, update the main model
                                self.model = temp_model
                                self.model_name = model_name
                                return response.text
                            except Exception as fallback_err:
                                print(f"DEBUG: Fallback to {model_name} failed: {str(fallback_err)}")
                                last_error = fallback_err
                                continue
                    
                    # If all fallbacks failed but were Quota errors, wait before retry
                    if attempt < max_retries - 1:
                        time.sleep(2 ** attempt)
                elif '404' in error_str:
                    # If model not found, try the next one immediately
                    for model_name in GEMINI_MODELS:
                         if model_name != self.model_name:
                            try:
                                self.model = genai.GenerativeModel(model_name)
                                self.model_name = model_name
                                return self.generate_content(prompt, temperature, max_retries=1)
                            except:
                                continue
                else:
                    # For other errors, just retry with backoff
                    if attempt < max_retries - 1:
                        time.sleep(1)
        
        # If all retries failed, provide helpful error message
        error_msg = str(last_error)
        if '429' in error_msg or 'quota' in error_msg.lower():
            raise Exception(
                "🚀 Gemini API Quota Exceeded.\n\n"
                "You have reached the free tier limit for Gemini results today. Please:\n"
                "1. Wait 1-2 minutes and try again.\n"
                "2. Check if you can switch to a different model in AI Studio.\n"
                "3. Or, use a different API key if available."
            )
        raise Exception(f"Failed to generate content: {error_msg}")
    
    def generate_itinerary(self, prompt):
        """Generate travel itinerary with optimized settings"""
        return self.generate_content(prompt, temperature=0.7)
    
    def modify_itinerary(self, prompt):
        """Modify existing itinerary"""
        return self.generate_content(prompt, temperature=0.6)
    
    def generate_safety_info(self, prompt):
        """Generate safety information"""
        return self.generate_content(prompt, temperature=0.5)
    
    def generate_transport_info(self, prompt):
        """Generate transportation comparison"""
        return self.generate_content(prompt, temperature=0.5)
    
    def chat_response(self, prompt):
        """Generate chat response for modifications"""
        return self.generate_content(prompt, temperature=0.7)


# Singleton instance
_gemini_service = None


def get_gemini_service(api_key=None):
    """Get or create Gemini service instance"""
    global _gemini_service
    
    if api_key:
        _gemini_service = GeminiService(api_key)
    elif _gemini_service is None:
        _gemini_service = GeminiService()
    
    return _gemini_service


def validate_api_key(api_key):
    """Validate if API key works"""
    try:
        import google.generativeai as genai
        genai.configure(api_key=api_key)
        
        # Try each model
        for model_name in GEMINI_MODELS:
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content("Say 'API key valid' in exactly those words")
                return True, f"API key is valid! Using model: {model_name}"
            except:
                continue
        
        return False, "All models failed. Your API key may have exceeded its quota."
    except Exception as e:
        return False, f"Invalid API key: {str(e)}"

