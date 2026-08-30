class ConversationMemory:
    def __init__(self):
        self.messages=[]
        
    def add_message(self,role:str,content:str):
        self.messages.append({
            "role":role,
            "content":content})
        
        
    def get_message(self):
        return self.messages
    
    def get_recent_messages(self,limit:int=6):
        return self.messages[-limit:]
    
    def clear_history(self):
        self.messages.clear()
        
memory=ConversationMemory()