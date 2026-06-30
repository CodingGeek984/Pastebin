
class PasteSchema:

    @staticmethod
    def validate_create(data):

        errors = []

        if not data.get('user_id'):
            errors.append('User_id is required')

        if not data.get("title"):
            errors.append("Title is required")

        if not data.get('content'):
            errors.append('content')

        if not data.get('syntax'):
            errors.append('Syntax is required')

        if not data.get('visibility'):
            errors.append('Visibility is required')

        if not data.get('password'):
            errors.append('Password is required')

        if not data.get('views'):
            errors.append('Views is required')
        
        return errors 