from django.core.exceptions import ValidationError
from django.contrib.auth import get_user_model

User = get_user_model()

def create_user_service(email: str, password: str, username: str) -> User:
    """
    Crea un usuario validando que no exista el email.
    Maneja el hash de la contraseña automáticamente.
    """
    if User.objects.filter(email=email).exists():
        raise ValidationError("El email ya está en uso.")

    user = User(
        email=email,
        username=username,
    )
    # set_password hashea la contraseña (BCrypt/PBKDF2) y no la guarda en texto plano
    user.set_password(password) 
    user.save()
    return user

def login_user_service(email: str, password: str) -> User:
    """
    Busca un usuario por email y verifica su contraseña.
    Si falla, lanza un error que el servidor gRPC capturará.
    """
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        raise ValidationError("Credenciales inválidas.")

    # check_password() compara el hash de la DB con el texto plano que entra
    if not user.check_password(password):
        raise ValidationError("Credenciales inválidas.")

    if not user.is_active:
        raise ValidationError("Usuario desactivado.")

    return user