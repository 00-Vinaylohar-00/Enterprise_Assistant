class ConversationMemory:
    def __init__(self):
        self.messages=[]
        self.active_document = None
        
    def add_message(self,role:str,content:str):
        self.messages.append({
            "role":role,
            "content":content})
        
    def get_message(self):
        return self.messages
    
    def get_recent_messages(self,limit:int=6):
        return self.messages[-limit:]
    
    def set_active_document(self, file_name: str):
        self.active_document = file_name
        
    def get_active_document(self):
        return self.active_document
    
    def clear_history(self):
        self.messages.clear()
        self.active_document = None
        
memory=ConversationMemory()