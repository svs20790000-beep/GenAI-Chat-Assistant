A web-based AI Chat Assistant using the Streamlit framework and the OpenAI API. It allows a user to enter an API key and a prompt to get real-time responses from an AI model.

## Key Components
User Interface (Streamlit): Creates a clean, centered web page titled "Query Assistant."

Features a sidebar where users can securely input their OpenAI API key.

Includes a main text input field for the user's questions.

API Integration:

Uses the openai library to connect to the gpt-3.5-turbo model.

Sets parameters like temperature (to control creativity) and max_tokens (to limit response length).

Logging System:

Configures a logging system that records application activity (and errors) into both a file (./logs/app.log) and the terminal console.

Error Handling:

Uses try-except blocks to catch API errors (like invalid keys or connection issues) and displays a user-friendly message while logging the technical details.