import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()


class Chat:
    chat = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY"),
    )


def simple_chat():
    conversation_history = [
        SystemMessage(content="You are a helpful assistant.")
    ]

    print("Simple Chatbot (type 'quit' to exit)")
    print("-" * 50)

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "quit":
            print("Goodbye 👋")
            break

        conversation_history.append(HumanMessage(content=user_input))

        response = Chat.chat.invoke(conversation_history)

        conversation_history.append(response)

        print(f"\nBot: {response.content}")


if __name__ == "__main__":
    simple_chat()
