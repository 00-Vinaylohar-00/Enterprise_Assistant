def build_prompt(context: str, question: str,history):
    prompt= f"""
    You are a helpful AI assistant.
    
    Answer the user's question ONLY using the context below.
    
    If the answer is not present in the context,
    say" I don't know"
    
    previous Conversation:
    {history}
    
    Context:
    {context}
    
    Question:
    {question} 
    """
    
    return prompt