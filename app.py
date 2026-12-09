from ollama import chat,ResponseError
import httpx


# def ask_llm(question):
#     response = chat(
#         model="llama3.2:3b",
#         messages=[
#             {
#                 "role": "user",
#                 "content": question
#             }
#         ]
#     )

#     return response.message.content


# answer = ask_llm("What is an AI agent? Explain simply.")

#upgraded 
# MODEL = "llama3.2:3b"

# messages = [
#     {
#         "role": "system",
#         "content": "You are a helpful AI tutor."
#     }
# ]


# def ask_llm(question):

#     # Step 1: Store the user's question
#     messages.append({
#         "role": "user",
#         "content": question
#     })

#     # Step 2: Send the conversation to Ollama
#     response = chat(
#         model=MODEL,
#         messages=messages
#     )

#     # Step 3: Extract the model's answer
#     answer = response.message.content

#     # Step 4: Store the assistant's answer
#     messages.append({
#         "role": "assistant",
#         "content": answer
#     })

#     return answer


# print(ask_llm("My name is Alex."))
# print(ask_llm("What is my name?"))
# print(messages)

#upgrade 2



# MODEL = "llama3.2:3b"

# SYSTEM_PROMPT = (
#     "You are Study Buddy, a friendly AI tutor. "
#     "Explain concepts in simple language. "
#     "Keep answers short, around 3 to 5 sentences, "
#     "unless the student asks for more detail."
# )

# messages = [
#     {
#         "role": "system",
#         "content":SYSTEM_PROMPT
#     }
# ]

# def ask_llm(question):

#     messages.append({
#         "role": "user",
#         "content": question
#     })

#     response = chat(
#         model=MODEL,
#         messages=messages
#     )

#     answer = response.message.content

#     messages.append({
#         "role": "assistant",
#         "content": answer
#     })

#     return answer


# def main():

#     print("Welcome to Study Buddy!")
#     print("Type 'exit' to quit.\n")

#     while True:

#         question = input("You: ").strip()

#         if question.lower() == "exit":
#             print("Goodbye!")
#             break

#         if question.lower() == "reset":
#             messages.clear()

#             messages.append({
#                 "role": "system",
#                 "content": SYSTEM_PROMPT
#             })

#             print("Conversation history cleared!")
#             continue

#         if not question:
#             continue

#         answer = ask_llm(question)

#         print(f"\nAI: {answer}\n")


# if __name__ == "__main__":
#     main()


# OOP PART

from tools import calculator
from router import route_question

class StudyBuddy:

    def __init__(self, model, system_prompt):
        self.model = model
        self.system_prompt = system_prompt

          # Tools available to our AI
        self.tools = [calculator]

        self.reset()

    def reset(self):
      
        self.messages = [
            {
                "role": "system",
                "content": self.system_prompt
            }
        ]

    def ask(self, question):

        self.messages.append({
            "role": "user",
            "content": question
        })

         # 2. Try our Python calculator router
        result = route_question(question)

        if result is not None:
            answer = f"The calculator result is {result}"

            self.messages.append({
                "role": "assistant",
                "content": answer
            })

            return answer  # Stops ask() here

        # Otherwise, ask Ollama

        try:
           
            response = chat(
                model=self.model,
                messages=self.messages
            )

        except (httpx.RequestError, ResponseError) as error:
            self.messages.pop()
            return f"Sorry, something went wrong: {error}"


    # 4. Extract Ollama's answer        
        answer = response.message.content

        self.messages.append({
        "role": "assistant",
        "content": answer
        })


        return answer


def main():

    buddy = StudyBuddy(
        model="llama3.2:3b",
       system_prompt=(
        "You are Study Buddy, a friendly AI tutor. "
        "Explain concepts in simple language. "
        "Keep answers short, around 3 to 5 sentences. "
        "When the user asks for arithmetic, request the calculator tool. "
        "Do not claim you used a calculator unless you actually requested it."
        )
    )

    print("Welcome to Study Buddy!")
    print("Type 'exit' to quit.")
    print("Type 'reset' to clear conversation history.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if question.lower() == "reset":
            buddy.reset()
            print("Conversation history cleared!\n")
            continue

        if not question:
            continue

        answer = buddy.ask(question)
        print(f"\nAI: {answer}\n")


if __name__ == "__main__":
    main()
