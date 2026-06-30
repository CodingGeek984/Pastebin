
class ApiToken:

    def __init__(self, user_id, name, token, last_used_at):
        self.user_id = user_id 
        self.name = name 
        self.token = token 
        self.last_used_at = last_used_at


    def to_dict(self):
        return {
            "user_id": self.user_id,
            "name": self.name,
            "token": self.token,
            "last_used_at": self.last_used_at
        }

    