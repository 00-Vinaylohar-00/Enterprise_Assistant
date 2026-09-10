from app.retriever.retriever import retrieve_documents
from app.memory.conversation_memory import memory
from app.rag.context_builder import build_context
from app.prompts.prompt_builder import build_prompt
from app.rag.source_extractor import extract_sources
from app.rag.answer_genrator import genrator_llm_answer
from app.services.document_service import find_relevant_file


def is_follow_up_question(question:str):
    
    """
    Check whether the current question appears to be
    a follow-up to the previous conversation.
    """

    follow_up_words = [
        "his",
        "her",
        "their",
        "they",
        "he",
        "she",
        "it",
        "its",
        "that",
        "this",
        "these",
        "those",
        "also",
        "more",
        "another",
        "what about",
        "how about"
    ]
    
    question_lower= question.lower()
    
    return any(
        word in question_lower
        for word in follow_up_words
    )

def generate_answer(question:str):
    
    active_document = memory.get_active_document()
    
    file_name=find_relevant_file(question)
    
    if file_name:
        active_document = file_name
        memory.set_active_document(file_name)
        
    elif active_document and is_follow_up_question(question):
        file_name = active_document
        
    else:
        file_name= None
    
    documents= retrieve_documents(question,file_name)
    
    if not documents:
        
        memory.add_message(
            "user",
            question
        )
        
        memory.add_message(
            "assistant",
            "Unable to retrieve relevant information "
            "from the uploaded PDFs. "
            "Please upload the relevant PDF."
         )
        
        return{
            "answer":(
                "Unable to retrive relevant information."
                "from the uploaded PDFs."
                "Plese upload the relevant PDF."
            ),
            "sources":[]
        }
   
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
    
    if answer.strip().lower() == "i don't know":
        return{
            "answer": answer,
            "sources": []
        }
    
    return {"answer":answer,
            "sources": extract_sources(documents)}
    



    