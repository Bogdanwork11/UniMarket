import secrets

def generate_secret_key(length: int = 32) -> str:
    """Генерирует криптографически безопасный ключ."""
    return secrets.token_urlsafe(length)

if __name__ == "__main__":
    print("Ваш новый SECRET_KEY:")
    print(generate_secret_key())
    print("\nСкопируйте его в .env файл!")