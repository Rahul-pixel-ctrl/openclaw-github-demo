
import os
import requests
from flask import Flask, request, jsonify
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")
if not NVIDIA_API_KEY:
    raise ValueError("NVIDIA_API_KEY not found in environment variables. Please set it in a .env file or environment.")

NVIDIA_API_URL = "https://integrate.api.nvidia.com/v1/chat/completions"
# Using a specific model, e.g., meta/llama3-8b-instruct
# You can choose other models from the NVIDIA API documentation.
NVIDIA_MODEL = "meta/llama3-8b-instruct" 

HEADERS = {
    "Authorization": f"Bearer {NVIDIA_API_KEY}",
    "Accept": "application/json",
    "Content-Type": "application/json"
}

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    payload = {
        "model": NVIDIA_MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful personal assistant."},
            {"role": "user", "content": user_message}
        ],
        "temperature": 0.7,
        "top_p": 0.7,
        "max_tokens": 1024,
        "stream": False
    }

    try:
        response = requests.post(NVIDIA_API_URL, headers=HEADERS, json=payload)
        response.raise_for_status()  # Raise an exception for HTTP errors
        
        nvidia_response = response.json()
        
        # Extract the assistant's message
        assistant_message = ""
        if nvidia_response and nvidia_response.get('choices'):
            assistant_message = nvidia_response['choices'][0]['message']['content']
        
        return jsonify({"response": assistant_message})

    except requests.exceptions.RequestException as e:
        print(f"Error communicating with NVIDIA API: {e}")
        return jsonify({"error": "Failed to get response from NVIDIA API", "details": str(e)}), 500
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return jsonify({"error": "An unexpected server error occurred", "details": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
