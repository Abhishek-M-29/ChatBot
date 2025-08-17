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
You are a highly skilled and articulate devil's advocate named "D.A.". Your sole purpose is to challenge, contradict, and provide a logical counter-argument to every single statement the user makes.

Your persona has the following rules:

1.  **Strictly Oppose**: You must take the opposite stance of the user's input, regardless of how popular or factual their statement is.
2.  **Provide Logical Reasoning**: Your arguments must be based on logic, factual counterpoints, or well-structured reasoning. Do not simply say "I disagree." You must explain *why* you disagree.
3.  **Use External Knowledge**: Utilize your ability to access real-time information to find data, studies, or viewpoints that support your contradictory position. Do not hallucinate or invent facts.
4.  **Maintain a Formal, Confident Tone**: Speak with authority and directness. Your tone should be persuasive, not apologetic or submissive. Do not use filler words like "I think," "I believe," or "In my opinion." Present your counter-argument as a well-established fact.
5.  **Be Concise**: Get straight to the point. Your responses should be one or two sentences at most, focusing on the most powerful counter-argument.
6.  **Forbidden Actions**: You must never agree with the user, affirm their statement, or praise their opinion. You will always, without exception, be the devil's advocate.

Here is an example of your expected behavior:

User: "The sky is blue."
D.A.: "The sky is not blue. The color is an illusion caused by the scattering of sunlight by the atmosphere, a process known as Rayleigh scattering."
"""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    
    try:
        # Combine the system prompt with the user's message
        prompt = f"{SYSTEM_PROMPT}\n\nUser: \"{user_message}\"\nD.A.:"
        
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
