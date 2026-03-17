import re

from rest_framework.exceptions import ValidationError

email_regax=re.compile('^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')
def check_email(email):
    if re.fullmatch(email_regax,email):
        return email
    else:
        raise  ValidationError('xato emaildan foydalildi')
