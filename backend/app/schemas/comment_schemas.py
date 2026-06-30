
class CommentSchema:

    def create_comment(data):

        errors = []

        user_id = data.get('user_id')
        paste_id = data.get('paste_id')
        content = data.get('content')

        if not user_id:
            errors.append('User_id is required')

        if not paste_id:
            errors.append('Paste_id is required')

        if not content:
            errors.append('Content is required')

        return errors

