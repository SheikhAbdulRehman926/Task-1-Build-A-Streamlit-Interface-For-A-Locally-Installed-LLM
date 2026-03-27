# Task 1: Build A Streamlit Interface For A Locally Installed LLM

## Objective
- Create a simple, interactive Streamlit web interface
- Connect it to a locally installed LLM via Ollama

---

## Requirements

### Core Functionality
- Initialize Streamlit app with clean UI
- Connect to Ollama endpoint → http://localhost:11434
- Accept user input (prompt/query)
- Send request to LLM backend
- Display generated response
- Ensure smooth API communication

---

## Features

### 1. Text Input Box
- Multi-line input support
- Accept user prompts/questions
- Submit via:
  - Button OR
  - Chat-style input

---

### 2. Response Display Area
- Show LLM output clearly
- Format:
  - Proper spacing
  - Markdown rendering
- Include loading/typing indicator

---

### 3. Conversation History Panel
- Store all interactions
- Display in:
  - Sidebar OR
  - Separate panel
- Include:
  - User query
  - Model response
  - Timestamp
- Allow review of past chats

---

### 4. Reset Button
- Clear current chat
- Reset UI state
- Optional: clear full history

---

## Technical Specifications

### Stack
- Python 3.8+
- Streamlit
- Requests

### API Endpoints
- POST /api/generate → Generate response
- GET  /api/tags     → List available models

### Backend Handling
- Connect to local Ollama service
- Handle:
  - Connection errors
  - Timeout issues
  - Invalid responses

---

## Optional Enhancements
- Model selection dropdown
- Parameter controls:
  - Temperature
  - Max tokens
- Export chat history (TXT)
- Copy-to-clipboard button
- Dark / Light mode toggle

---

## Expected Outcome
- Fully functional chat interface
- Local LLM interaction (ChatGPT-like experience)
- Maintains conversation context
- Smooth UX with real-time responses

---

## Testing Checklist

- [ ] Verify Ollama connection
- [ ] Test multiple queries
- [ ] Validate response generation
- [ ] Confirm history storage
- [ ] Test reset functionality
- [ ] Handle edge cases:
      - Empty input
      - Long responses
      - API failure

---

## Summary
Build a Streamlit-based chatbot UI that connects to a locally running LLM using Ollama, supports conversation history, and provides a seamless interactive experience.
