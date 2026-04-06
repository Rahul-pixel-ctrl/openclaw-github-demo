# NVIDIA Chatbot Personal Assistant

A simple chatbot that uses the NVIDIA LLM API to act as a personal assistant.

## Features

-   Interactive chat interface.
-   Utilizes NVIDIA's powerful LLM models for generating responses.
-   Easy to set up and run.

## Setup Instructions

### 1. Obtain an NVIDIA API Key

1.  Go to the [NVIDIA AI Playground](https://ai.nvidia.com/).
2.  Sign in or create an account.
3.  Navigate to the "API Keys" section and generate a new API key.
4.  Copy this key.

### 2. Backend Setup

1.  Navigate to the `backend` directory:
    ```bash
    cd backend
    ```
2.  Create a `.env` file by copying `.env.example`:
    ```bash
    cp .env.example .env
    ```
3.  Open the newly created `.env` file and paste your NVIDIA API key:
    ```
    NVIDIA_API_KEY=YOUR_NVIDIA_API_KEY_HERE
    ```
    Replace `YOUR_NVIDIA_API_KEY_HERE` with the key you obtained from NVIDIA.
4.  Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```
5.  Run the Flask backend server:
    ```bash
    flask run
    ```
    The server will typically run on `http://127.0.0.1:5000`.

### 3. Frontend Setup

1.  Navigate to the `frontend` directory:
    ```bash
    cd frontend
    ```
2.  Open `index.html` in your web browser.

### 4. Interacting with the Chatbot

-   Type your messages into the input field at the bottom of the chat interface and press Enter or click the "Send" button.
-   The chatbot will respond using the NVIDIA LLM API.

## Project Structure

```
.
├── backend/
│   ├── app.py              # Flask application for API interaction
│   ├── requirements.txt    # Python dependencies
│   └── .env.example        # Example environment variables file
├── frontend/
│   ├── index.html          # HTML for the chat interface
│   └── script.js           # JavaScript for frontend logic
└── README.md               # Project README file
```
