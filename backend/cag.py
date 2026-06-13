"""Base placeholder for student implementation."""

def apply_context(user_id: str, question: str, base_answer: str, context_items: dict) -> str:
    """
    Aplica el contexto persistente del usuario para influenciar y enriquecer
    la respuesta base generada por el RAG.
    """
    # Si el usuario no tiene ninguna preferencia o contexto guardado, devolvemos la respuesta base
    if not context_items:
        return base_answer

    # Construimos un bloque de texto formateado con las preferencias del usuario
    context_instructions = []
    for key, value in context_items.items():
        context_instructions.append(f"- {key}: {value}")
    
    # Unimos todas las preferencias en un solo string separado por saltos de línea
    context_str = "\n".join(context_instructions)

    # Modificamos la respuesta final integrando el contexto del usuario.
    # Esto le da la instrucción explícita al sistema de adaptar su comportamiento.
    modified_answer = (
        f"segun la base de conocimiento del curso: {base_answer}\n\n"
        f"nota de contexto para el usuario {user_id}:\n"
        f"el sistema adapta esta respuesta considerando las siguientes preferencias:\n{context_str}"
    )

    return modified_answer