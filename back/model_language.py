from dotenv import load_dotenv
load_dotenv()

import requests
import sys
import os
import json
from datetime import datetime
from profile_manager import ProfileManager

# --- VARIABLES DE ENTORNO PARA MISTRAL ---
MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
MISTRAL_BASE_URL = os.getenv("MISTRAL_BASE_URL")
MISTRAL_MODEL = os.getenv("MISTRAL_MODEL")

HISTORY_FILE = "chat_history.json"


def load_chat_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r') as f:
            return json.load(f)
    return {"messages": []}


def save_chat_history(history):
    with open(HISTORY_FILE, 'w') as f:
        json.dump(history, f, indent=2)


def process_command(text, profile_manager):
    """Procesa comandos conversacionales"""

    # Comando para crear nuevo modelo
    if text.lower().startswith("crea un nuevo modelo de entrenamiento"):
        try:
            if "nombre del modelo:" in text.lower():
                model_name = text.lower().split("nombre del modelo:")[1].strip().strip('"')
                result = profile_manager.start_training(model_name)
                return result
            else:
                return "Por favor, especifica el nombre del modelo usando 'Nombre del modelo:'"
        except Exception as e:
            return f"Error al crear el modelo: {str(e)}"

    # Comando para finalizar entrenamiento
    elif text.lower() == "entrenamiento finalizado":
        result = profile_manager.finish_training()
        return result

    # Comando para activar modelo
    elif text.lower().startswith("activa el modelo entrenado con nombre"):
        model_name = text.split("nombre")[1].strip()
        result = profile_manager.activate_profile(model_name)
        return result

    # Comando para desactivar modelo
    elif text.lower().startswith("desactiva el modelo con nombre"):
        model_name = text.split("nombre")[1].strip()
        result = profile_manager.deactivate_profile()
        return result

    # Comando para borrar modelo
    elif text.lower().startswith("borra el modelo entrenado con nombre"):
        model_name = text.split("nombre")[1].strip()
        result = profile_manager.delete_profile(model_name)
        return result

    # Si no es comando y hay entrenamiento activo
    elif profile_manager.training_mode:
        profile_manager.add_training_data(text)
        return "Información añadida al entrenamiento"

    return None



def ask_deepseek(prompt, profile_manager):
    """Función principal de interacción con la IA (ahora usando Mistral)"""
    history = load_chat_history()

    # Primero procesamos si es un comando
    command_response = process_command(prompt, profile_manager)
    if command_response:
        history["messages"].append({
            "role": "user",
            "content": prompt,
            "timestamp": datetime.now().isoformat()
        })
        history["messages"].append({
            "role": "assistant",
            "content": command_response,
            "timestamp": datetime.now().isoformat()
        })
        save_chat_history(history)
        print("\nAsistente:", command_response)
        return command_response

    # Conversación normal
    messages = []

    # Agregar instrucciones del perfil activo
    active_context = profile_manager.get_active_context()
    if active_context:
        messages.append({
            "role": "system",
            "content": active_context["instructions"]
        })

    # Historial reciente
    messages.extend([
        {"role": msg["role"], "content": msg["content"]}
        for msg in history.get("messages", [])[-5:]
    ])

    # Mensaje del usuario
    messages.append({"role": "user", "content": prompt})

    # Guardar mensaje del usuario
    history["messages"].append({
        "role": "user",
        "content": prompt,
        "timestamp": datetime.now().isoformat()
    })

    # --- MISTRAL REQUEST ---
    data = {
        "model": MISTRAL_MODEL,
        "messages": messages
    }

    headers = {
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json"
    }

    endpoint = f"{MISTRAL_BASE_URL}/chat/completions"

    try:
        response = requests.post(endpoint, json=data, headers=headers)

        if response.ok:
            result = response.json()
            response_text = result['choices'][0]['message']['content']

            # Guardamos la respuesta en el historial
            history["messages"].append({
                "role": "assistant",
                "content": response_text,
                "timestamp": datetime.now().isoformat()
            })
            save_chat_history(history)

            print("\nAsistente:", response_text)
            return response_text

        else:
            error_message = f"ERROR: {response.status_code} - {response.text}"
            print("\nError:", error_message)
            return error_message

    except Exception as e:
        error_message = f"Error de conexión: {str(e)}"
        print("\nError:", error_message)
        return error_message



if __name__ == "__main__":
    profile_manager = ProfileManager()
    profile_manager.load_profiles()

    if len(sys.argv) < 2:
        print("\nUso:")
        print("1. Crear nuevo modelo:")
        print('   python3 model_language.py "crea un nuevo modelo de entrenamiento con nombre del modelo: Profesor de Historia"')
        print("\n2. Añadir información al entrenamiento:")
        print('   python3 model_language.py "cualquier información para el entrenamiento"')
        print("\n3. Finalizar entrenamiento:")
        print('   python3 model_language.py "entrenamiento finalizado"')
        print("\n4. Activar modelo:")
        print('   python3 model_language.py "activa el modelo entrenado con nombre Profesor de Historia"')
        print("\n5. Desactivar modelo:")
        print('   python3 model_language.py "desactiva el modelo con nombre Profesor de Historia"')
        print("\n6. Borrar modelo:")
        print('   python3 model_language.py "borra el modelo entrenado con nombre Profesor de Historia"')
        print("\n7. Listar modelos:")
        print('   python3 model_language.py --list-profiles')
        print("\n8. Conversación normal:")
        print('   python3 model_language.py "tu pregunta aquí"')
    else:
        command = sys.argv[1]
        if command == "--list-profiles":
            profiles = profile_manager.profiles
            print("\nModelos disponibles:")
            for name, profile in profiles.items():
                status = "ACTIVO" if name == profile_manager.active_profile else "inactivo"
                created_at = profile.get("created_at", "Fecha desconocida")
                print(f"- {name} ({status}) - Creado: {created_at}")
        else:
            prompt = command
            ask_deepseek(prompt, profile_manager)
