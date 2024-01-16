from enum import Enum

class Errors(Enum):
    EMAIL_ALREADY_LINKED = 'Cet email est déjà lié à un compte!'
    LOGIN_ALREADY_LINKED = 'Ce nom d\'utilisateur est déjà lié à un compte !'
    ALL_INPUTS_MUST_BE_FILLED = 'Tous les champs doivent être remplis !'
    LOGIN_OR_PASSWORD_INCORRECT = 'Le nom d\'utilisateur ou le mot de passe est incorrect !'