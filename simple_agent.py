# from google import genai

# client=genai.Client()

# reply=client.interactions.create(
#     model="gemini-3.8-flash",
#     input="Explain why we are storing the API key in laptop environment variables instead of hardcoding it in the code or using a .env file in the project folder? Explain me in simple words?"
# )

# print(reply.tools)


import os
import dotenv
dotenv.load_dotenv()

from google import genai

gemini_api_key=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=gemini_api_key)

reply=client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="Explain what is api in one line"
)
# usage=reply.usage
# print(type(reply))
print(reply.output_text)
# print(reply.steps)
# print(reply.tools)
# print(usage.initial_input_tokens)
# print(usage.total_output_tokens)
# print(usage.total_input_tokens)

# print(reply.output_text.split(" "))