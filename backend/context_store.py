"""Base placeholder for student implementation."""

class ContextStore:
    def __init__(self):
        self._storage = {}

    def save(self, user_id: str, key: str, value: str):
        """Guarda o actualiza un par clave-valor para un usuario específico."""
        if user_id not in self._storage:
            self._storage[user_id] = {}
        self._storage[user_id][key] = value

    def list_for_user(self, user_id: str) -> list:
        """Devuelve una lista de diccionarios con el contexto del usuario."""
        if user_id not in self._storage:
            return []
        
        # Transformamos el diccionario {key: value} en una lista de [{ "key": k, "value": v }]
        return [{"key": k, "value": v} for k, v in self._storage[user_id].items()]