import openai
import streamlit as st
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("./logs/app.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


# --- CONFIGURATION ---
st.set_page_config(page_title="Chat Assistant", layout="centered")
st.title("Query Assistant")

# Sidebar for API Key and Settings
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Enter OpenAI API Key", type="password")

def chat_with_model(prompt):
    if api_key:
        try:
            openai.api_key = api_key
            response=openai.ChatCompletion.create(
                model='gpt-3.5-turbo',
                messages=[
                    {'role':'assistant','content':'you are a helpful assistant'},
                    {'role':'user','content':prompt}
                ],
                max_tokens=300,
                n=1,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            logger.error(f"Generation error: {e}") 
            return f"Error: {str(e)}"
    else:
        return "Please enter your API Key in the sidebar."

prompt = st.text_input("User:", key="user_input_main")
 

if prompt:
    if api_key:
        with st.spinner("Searching for answers..."):
            ai_response =  chat_with_model(prompt)
            st.markdown("### Answer")
            st.write(ai_response)
    else:
        st.warning("Please enter your OpenAI API Key in the sidebar to begin.")
                       
        

