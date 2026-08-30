from app.services.openai_service import ask_gpt

print("="*50)
print("Enterprise Knowlwdege Assistant")
print("="*50)
print("Type 'exit to quit")
print("="*50)

while True:
    question=input("\nYou: ")
    if question.lower()=="exit":
        print("Good Bye")
        break

    answer=ask_gpt(question)
    print("\nAI :", answer)
    