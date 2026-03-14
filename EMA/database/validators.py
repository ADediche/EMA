from django.core.validators import RegexValidator

latin_validator = RegexValidator(
    regex=r'^[a-zA-Z0-9_]+$',
    message='Only latin characters, numbers and underscores are allowed.',
    code='invalid_latin'
)

name_validator = RegexValidator(
    regex=r'^(?=.*[а-яёА-ЯЁ])[а-яёА-ЯЁ ]+$',
    message='Only cyrillic characters and space.',
    code='invalid_latin'
)

phone_validator = RegexValidator(
    regex=r'^[0-9]{11}$',
)
# is it need?
# password_validator = RegexValidator(
#     regex=r'^[a-zA-Z0-9]*$',
#     message='Only latin letters and numbers.',
#     code='invalid_password'
# )
