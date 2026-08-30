from app.rag.rag_chain import genrate_answer

question = input("Hello Ask your question: ")

answer=genrate_answer(question)

print("\n Answer\n")
print(answer)