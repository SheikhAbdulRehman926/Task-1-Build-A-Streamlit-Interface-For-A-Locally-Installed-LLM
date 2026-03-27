import streamlit as st
import requests
from datetime import datetime

# Configure page
st.set_page_config(
    page_title="Local LLM Chat Interface",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "conversation_history" not in st.session_state:
    st.session_state.conversation_history = []

OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_CHAT_URL = f"{OLLAMA_BASE_URL}/api/chat"
OLLAMA_TAGS_URL = f"{OLLAMA_BASE_URL}/api/tags"

def query_ollama(messages, model="llama2", temperature=0.7, top_p=0.9, num_predict=500):
    """Send chat messages to locally running Ollama model (Ollama /api/chat)."""
    try:
        payload = {
            "model": model,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": float(temperature),
                "top_p": float(top_p),
                "num_predict": int(num_predict),
            }
        }
        
        response = requests.post(OLLAMA_CHAT_URL, json=payload, timeout=120)
        
        if response.status_code == 200:
            data = response.json()
            msg = (data.get("message") or {}).get("content")
            return msg or "No response generated."
        else:
            return f"Error: Unable to connect to Ollama. Status code: {response.status_code}"
    
    except requests.exceptions.ConnectionError:
        return "Error: Could not connect to Ollama. Please make sure Ollama is running locally."
    except requests.exceptions.Timeout:
        return "Error: Request to Ollama timed out. The model may be still loading or generating."
    except Exception as e:
        return f"Error: {str(e)}"

def get_available_models():
    """Get list of available models from Ollama"""
    try:
        response = requests.get(OLLAMA_TAGS_URL, timeout=3)
        if response.status_code == 200:
            models = response.json().get("models", [])
            return [model["name"] for model in models]
        return ["llama2", "mistral", "codellama"]  # Default fallback
    except:
        return ["llama2", "mistral", "codellama"]  # Default fallback

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Model selection
    available_models = get_available_models()
    selected_model = st.selectbox(
        "Select Model",
        available_models,
        help="Choose which Ollama model to use"
    )

    st.divider()
    st.subheader("🧠 Generation")
    temperature = st.slider("Temperature", min_value=0.0, max_value=2.0, value=0.7, step=0.1)
    top_p = st.slider("Top-p", min_value=0.0, max_value=1.0, value=0.9, step=0.05)
    num_predict = st.slider("Max tokens (num_predict)", min_value=16, max_value=4096, value=500, step=16)
    
    st.divider()
    
    # Conversation management
    st.subheader("💬 Conversation")
    
    if st.button("🔄 Reset Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.conversation_history = []
        st.rerun()
    
    if st.button("🗑️ Clear History", use_container_width=True):
        st.session_state.conversation_history = []
        st.rerun()
    
    st.divider()
    
    # Export conversation
    if st.session_state.messages:
        conversation_text = "\n\n".join([
            f"{msg['role'].capitalize()}: {msg['content']}" 
            for msg in st.session_state.messages
        ])
        st.download_button(
            label="📥 Export Conversation",
            data=conversation_text,
            file_name=f"conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )
    
    st.divider()
    
    # Status indicator
    st.subheader("🔌 Status")
    try:
        requests.get(OLLAMA_TAGS_URL, timeout=2)
        st.success("✅ Connected to Ollama")
    except:
        st.error("❌ Ollama not connected")

# Main chat interface
st.title("🤖 Local LLM Chat Interface")
st.caption(f"Currently using: {selected_model}")

# Display conversation history panel
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("💬 Chat")
    
    # Display chat messages
    chat_container = st.container()
    with chat_container:
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me anything..."):
        # Add user message to chat
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = query_ollama(
                    messages=st.session_state.messages,
                    model=selected_model,
                    temperature=temperature,
                    top_p=top_p,
                    num_predict=num_predict,
                )
                st.markdown(response)
        
        # Add assistant response to chat
        st.session_state.messages.append({"role": "assistant", "content": response})
        
        # Add to conversation history
        st.session_state.conversation_history.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "user": prompt,
            "assistant": response,
            "model": selected_model
        })

with col2:
    st.subheader("📜 Conversation History")
    
    if st.session_state.conversation_history:
        history_container = st.container(height=400)
        with history_container:
            for idx, conv in enumerate(reversed(st.session_state.conversation_history)):
                with st.expander(f"Message {len(st.session_state.conversation_history) - idx}"):
                    st.caption(f"Time: {conv['timestamp']}")
                    st.caption(f"Model: {conv['model']}")
                    st.markdown(f"**User:**\n\n{conv['user']}")
                    st.markdown(f"**Assistant:**\n\n{conv['assistant']}")
    else:
        st.info("No conversation history yet. Start chatting!")