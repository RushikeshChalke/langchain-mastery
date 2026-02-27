"""
My first LangChain program
Testing that everything is installed correctly
"""

from langchain_core.messages import HumanMessage, SystemMessage

# Create messages
messages = [
    SystemMessage(content="You are a helpful assistant teaching LangChain"),
    HumanMessage(content="What is LangChain in one sentence?")
]

# Display the messages
print("=" * 50)
print("MY FIRST LANGCHAIN PROGRAM")
print("=" * 50)
print(f"\nSystem: {messages[0].content}")
print(f"\nHuman: {messages[1].content}")
print("\n" + "=" * 50)
print("✅ LangChain is installed and working!")
print("=" * 50)
