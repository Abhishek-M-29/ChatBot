import os
import google.generativeai as genai
from dotenv import load_dotenv

def verify_gemini_api_key():
    """
    This script loads the Gemini API key from a .env file,
    verifies it, and tries to connect to the Google AI service.
    """
    print("--- Starting API Key Verification ---")
    
    # 1. Load the .env file
    try:
        load_dotenv()
        print("Successfully loaded the .env file.")
    except Exception as e:
        print(f"Error: Could not load the .env file. Make sure it's in the same directory as this script.")
        print(f"Details: {e}")
        return

    # 2. Get the API key from the environment
    api_key = os.environ.get("GEMINI_API_KEY")
    
    if not api_key or api_key == "YOUR_GEMINI_API_KEY":
        print("\nError: GEMINI_API_KEY not found or not set in your .env file.")
        print("Please make sure your .env file contains a line like: GEMINI_API_KEY='your_real_api_key'")
        return
        
    print("Successfully found the GEMINI_API_KEY environment variable.")
    # For security, we'll only show the first and last few characters
    print(f"Key found starts with: '{api_key[:4]}...' and ends with: '...{api_key[-4:]}'")

    # 3. Try to use the key to connect to the service
    print("\nAttempting to configure the Gemini API...")
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash')
        print("Successfully configured the Gemini API.")
        
        print("Attempting a test API call...")
        # Make a simple, non-costly API call
        response = model.generate_content("hello", safety_settings={'HARM_CATEGORY_HARASSMENT': 'BLOCK_NONE'})
        
        if response.text:
            print("\n--- Verification Successful! ---")
            print("Your API key is valid and working correctly.")
        else:
            print("\n--- Verification Failed ---")
            print("The API call did not return text, but there was no error. Check your Google AI Studio project settings.")

    except Exception as e:
        print("\n--- Verification Failed ---")
        print("An error occurred while trying to use the API key.")
        print("This usually means the key is invalid, expired, or has been copied incorrectly.")
        print(f"\nError Details: {e}")

if __name__ == "__main__":
    verify_gemini_api_key()
