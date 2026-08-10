user_memory = {}

def remember(user_id, text):
    user_memory[user_id] = text

def recall(user_id):
    return user_memory.get(user_id, "")