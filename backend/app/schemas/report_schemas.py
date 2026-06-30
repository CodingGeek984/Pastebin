
class ReportSchema:

    def validate_create(data):

        errors = []

        if not data.get('user_id'):
            errors.append('User ID is required')

        if not data.get('paste_id'):
            errros.append('Paste ID is required')

        if not data.get('reason'):
            errors.append('Reason is required')

        if not data.get('status'):
            errors.append('Status is required')

        return errors

    