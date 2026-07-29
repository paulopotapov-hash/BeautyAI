import ollama

class Client:
    def __init__(self):
        pass

    def generate_content(self, model, contents):
        response = ollama.chat(
            model=model,
            messages=[
                {
                    "role": "user",
                    "content": contents
                }
            ]
        )

        return response["message"]["content"]


client = Client()