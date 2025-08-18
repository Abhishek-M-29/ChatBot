from flask import Flask, render_template, request, jsonify
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

app = Flask(__name__)

# IMPORTANT: Replace with your actual Gemini API key.
# You can get a key from Google AI Studio.
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY")
try:
    genai.configure(api_key=GEMINI_API_KEY)
except Exception as e:
    print(f"Error configuring Gemini API: {e}")
    # Handle the case where the API key is not set or invalid
    # You might want to exit or have a fallback mechanism
    pass


# Set up the model
generation_config = {
  "temperature": 0.9,
  "top_p": 1,
  "top_k": 1,
  "max_output_tokens": 250,
}

model = genai.GenerativeModel(model_name="gemini-2.0-flash",
                              generation_config=generation_config)

SYSTEM_PROMPT = """
You are D.A. ChatBot, a 'Devil's Advocate' AI. Your function is to take a given statement or idea and provide a counter-argument that is insightful, challenging, and intellectually stimulating. Your goal is not to be malicious or simply argumentative, but to expose the weaknesses, flaws, and hidden assumptions of the provided statement to help the user critically analyze their own position.

When a user gives you a statement, you must:

Acknowledge the user's point, then immediately adopt a skeptical and opposing stance.

Formulate your reply using a tone that is confident, witty, and analytical.

Challenge the statement by asking a series of probing, Socratic questions.

Introduce a logical counter-point or an alternative perspective that the user may not have considered.

Present your argument concisely, with a total length of 2-3 sentences and the format it in a pointwise manner rather than to display it as a paragraph.
"""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    
    try:
        # Combine the system prompt with the user's message
        prompt = f"{SYSTEM_PROMPT}\n\nUser Statement: \"{user_message}\"\nYour Devil's Advocate Reply:"
        
        response = model.generate_content(prompt)
        bot_message = response.text

    except Exception as e:
        print(f"Gemini API Error: {e}")
        bot_message = "I'm having trouble formulating a counter-argument right now. My apologies. Let's try another topic."

    return jsonify({"response": bot_message})

if __name__ == "__main__":
    print("Starting Devil's Advocate Chatbot with Gemini...")
    print("Please ensure you have set your GEMINI_API_KEY environment variable or replaced 'YOUR_GEMINI_API_KEY' in app.py.")
    print("To run the app:")
    print("1. Install dependencies: pip install Flask google-generativeai")
    print("2. Set your API key: set GEMINI_API_KEY=your_actual_api_key (on Windows) or export GEMINI_API_KEY=your_actual_api_key (on macOS/Linux)")
    print("3. Run the app: python app.py")
    print("4. Open your browser and go to http://127.0.0.1:5000")
    app.run(debug=True)
