from app.rag.rag_chain import generate_answer

while True:
    question=input("\n Ask Question(type 'exit to quit):")
    
    if question.lower()=="exit":
        break

    answer=generate_answer(question)
    
    print("\nAnswer:\n")
    
    print(answer)