from app.retriever.retriever import retrieve_documents
from app.memory.conversation_memory import memory
from app.rag.context_builder import build_context
from app.prompts.prompt_builder import build_prompt
from app.rag.source_extractor import extract_sources
from app.rag.answer_genrator import genrator_llm_answer

def generate_answer(question:str):
    
    memory.add_message("user",question)
    
    documents= retrieve_documents(question)
    
    context=build_context(documents)
    
    history=memory.get_recent_messages()
    
    prompt=build_prompt(
        context=context,
        question=question,
        history=history)
    
    answer=genrator_llm_answer(prompt)
    
    memory.add_message(
        role="assistant",
        content=answer
    )
    
    return {"answer":answer,
            "sources": extract_sources(documents)}
    



    