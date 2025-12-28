# My First Simple AI - by Shivani
# Date: December 27, 2024
# A rule-based AI (no API needed!)

import random

print("=" * 40)
print("   MY FIRST AI PROJECT")
print("   Created by: Shivani")
print("=" * 40)
print("\nAsk me about AI! (Type 'quit' to exit)\n")

# AI knowledge base
responses = {
    "gen ai": [
        "Generative AI creates new content like text, images, and code!",
        "Gen AI uses models like GPT and Claude to generate responses.",
        "It's the technology behind ChatGPT and similar tools!"
    ],
    "rag": [
        "RAG means Retrieval Augmented Generation.",
        "It retrieves information before generating answers.",
        "RAG reduces AI hallucinations by using real data!"
    ],
    "agent": [
        "AI agents can use tools and take actions.",
        "They can reason, plan, and execute tasks.",
        "Agents are more autonomous than regular AI!"
    ],
    "python": [
        "Python is the main language for AI development.",
        "It's easy to learn and has great AI libraries.",
        "Libraries like LangChain make AI development easier!"
    ],
    "hello": [
        "Hello! I'm your AI assistant created by Shivani!",
        "Hi there! Ask me about Gen AI, RAG, or Python!",
        "Hey! Ready to learn about AI?"
    ]
}

def get_response(user_input):
    user_input = user_input.lower()
    
    for keyword, replies in responses.items():
        if keyword in user_input:
            return random.choice(replies)
    
    return "That's interesting! I'm still learning. Ask me about Gen AI, RAG, agents, or Python!"

# Main loop
while True:
    user_input = input("You: ")
    
    if user_input.lower() == 'quit':
        print("\nGoodbye! Thanks for chatting! 👋")
        break
    
    if not user_input.strip():
        continue
    
    response = get_response(user_input)
    print(f"AI: {response}\n")

print("\n✅ Day 1 Complete - First AI by Shivani!")


# https://github.com/guntakashivani/Gen-AI.git