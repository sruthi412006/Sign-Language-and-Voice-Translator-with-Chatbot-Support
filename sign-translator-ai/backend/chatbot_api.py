import requests

HF_API_URL = "https://api-inference.huggingface.co/models/facebook/blenderbot-400M-distill"

# You can also use other models like mistralai/Mistral-7B-Instruct

headers = {
    "Authorization": "Bearer YOUR_HF_TOKEN"
}

def get_chat_response(message):
    try:
        payload = {
            "inputs": message
        }

        response = requests.post(HF_API_URL, headers=headers, json=payload)
        result = response.json()

        # HuggingFace returns different formats depending on model
        if isinstance(result, list):
            return result[0].get("generated_text", "Sorry, no response")
        elif isinstance(result, dict):
            return result.get("generated_text", "Sorry, no response")
        else:
            return "No response"

    except Exception as e:
        return f"Error: {str(e)}"