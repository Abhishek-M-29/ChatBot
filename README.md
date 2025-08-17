# D.A. ChatBot

D.A. ChatBot is a web-based chatbot that acts as a devil's advocate, challenging your statements with logical counter-arguments. It's built with Python, Flask, and the Google Gemini API to provide dynamic and engaging conversations.

## Features

-   **Devil's Advocate Persona**: The chatbot is designed to always take the opposing viewpoint.
-   **Real-time Counter-arguments**: Uses the Google Gemini API to generate well-reasoned counter-arguments.
-   **Modern UI**: A clean and responsive user interface with a glassmorphism design.
-   **Markdown Rendering**: The chatbot's responses are rendered as Markdown, allowing for formatted text.

## Tech Stack

-   **Backend**: Python, Flask
-   **Frontend**: HTML, CSS, JavaScript
-   **API**: Google Gemini API

## Setup and Installation

1.  **Clone the repository:**
    ```
    git clone https://github.com/Abhishek-M-29/ChatBot.git
    ```
2.  **Navigate to the project directory:**
    ```
    cd ChatBot
    ```
3.  **Create a virtual environment:**
    ```
    python -m venv .venv
    ```
4.  **Activate the virtual environment:**
    -   On Windows:
        ```
        .venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```
        source .venv/bin/activate
        ```
5.  **Install the dependencies:**
    ```
    pip install -r requirements.txt
    ```

## Configuration

1.  **Create a `.env` file** in the root of the project.
2.  **Add your Gemini API key** to the `.env` file:
    ```
    GEMINI_API_KEY="your_actual_api_key"
    ```

## Usage

1.  **Run the application:**
    ```
    python app.py
    ```
2.  **Open your browser** and go to `http://127.0.0.1:5000`.
3.  **Start a conversation** with the D.A. ChatBot.
