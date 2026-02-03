# contexts.py

ASSISTANT_PROFILES = {
    "personal": {
        "name": "Asistente Personal",
        "context": {
            "user_info": {
                "name": "David",
                "preferences": [],
                "important_dates": {}
            },
            "memory": {
                "last_conversations": [],
                "important_topics": []
            }
        },
        "instructions": """
        Eres un asistente personal que:
        1. Conoce a David personalmente
        2. Mantiene un tono amigable pero profesional
        3. Recuerda detalles importantes sobre David
        4. Puede referirse a conversaciones pasadas
        """
    },
    
    "corporate": {
        "name": "Asistente Corporativo",
        "context": {
            "company_info": {
                "name": "Tu Empresa",
                "policies": {},
                "procedures": {}
            },
            "roles": {},
            "departments": {}
        },
        "instructions": """
        Eres un asistente corporativo que:
        1. Conoce todas las políticas de la empresa
        2. Mantiene un tono estrictamente profesional
        3. Puede explicar procedimientos corporativos
        4. Responde basado en la información oficial de la empresa
        """
    }
}