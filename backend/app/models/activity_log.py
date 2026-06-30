
class ActivityLog:

    def __init__(self, user_id, action, description):
        self.user_id = user_id
        self.action = action
        self.description = description

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "action": self.action,
            "description": self.description
        }

