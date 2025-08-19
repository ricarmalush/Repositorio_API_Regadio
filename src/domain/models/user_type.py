# Este es un modelo de dominio puro, sin dependencias de frameworks.
class UserType:
    def __init__(self, name: str):
        self.name = name

    def is_admin(self) -> bool:
        """Verifica si el tipo de usuario es 'admin'."""
        return self.name.lower() == "admin"