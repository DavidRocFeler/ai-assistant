# profile_manager.py

import json
from datetime import datetime

class ProfileManager:
    def __init__(self):
        self.profiles = {}
        self.active_profile = None
        self.training_mode = False
        self.current_training = None
        self.load_profiles()  # Intentamos cargar perfiles existentes al iniciar

    def start_training(self, profile_name):
        """Inicia el modo entrenamiento para un nuevo perfil"""
        # Verificar si ya hay un entrenamiento en curso
        if self.training_mode and self.current_training:
            current_profile = self.current_training["name"]
            return f"Error: Ya hay un entrenamiento en curso para el modelo '{current_profile}'. Por favor, finaliza ese entrenamiento primero con el comando 'entrenamiento finalizado'"
        
        print(f"DEBUG: Iniciando entrenamiento para {profile_name}")  # Debug line
        self.training_mode = True
        self.current_training = {
            "name": profile_name,
            "created_at": datetime.now().isoformat(),
            "training_data": [],
            "instructions": ""
        }
        self.save_profiles()  # Guardamos el estado inicial
        return f"Iniciando entrenamiento para: {profile_name}"

    def add_training_data(self, data):
        """Añade datos al entrenamiento actual"""
        print(f"DEBUG: Añadiendo datos al entrenamiento: {data[:50]}...")  # Debug line
        if self.training_mode and self.current_training:
            self.current_training["training_data"].append({
                "content": data,
                "timestamp": datetime.now().isoformat()
            })
            self.save_profiles()  # Guardamos después de cada actualización
            return "Información añadida al entrenamiento"
        return False

    def finish_training(self):
        """Finaliza el modo entrenamiento y guarda el perfil"""
        print(f"DEBUG: Finalizando entrenamiento")  # Debug line
        if self.training_mode and self.current_training:
            # Construir las instrucciones basadas en los datos de entrenamiento
            instructions = "Eres un experto profesor con el siguiente conocimiento y características:\n"
            for data in self.current_training["training_data"]:
                instructions += f"- {data['content']}\n"
            
            # Guardar el perfil completo
            self.profiles[self.current_training["name"]] = {
                "name": self.current_training["name"],
                "instructions": instructions,
                "created_at": self.current_training["created_at"],
                "training_data": self.current_training["training_data"]
            }
            
            # Resetear el modo entrenamiento
            profile_name = self.current_training["name"]
            self.training_mode = False
            self.current_training = None
            self.save_profiles()
            return f"Entrenamiento finalizado para: {profile_name}"
        return "No hay entrenamiento activo para finalizar"

    def activate_profile(self, profile_name):
        """Activa un perfil específico"""
        print(f"DEBUG: Activando perfil {profile_name}")  # Debug line
        if profile_name in self.profiles:
            self.active_profile = profile_name
            self.save_profiles()
            return f"Perfil {profile_name} activado"
        return f"Perfil {profile_name} no encontrado"

    def deactivate_profile(self):
        """Desactiva el perfil actual"""
        if self.active_profile:
            profile = self.active_profile
            self.active_profile = None
            self.save_profiles()
            return f"Perfil {profile} desactivado"
        return "No hay perfil activo"

    def get_active_context(self):
        """Obtiene el contexto del perfil activo"""
        if self.active_profile and self.active_profile in self.profiles:
            return self.profiles[self.active_profile]
        return None

    def get_training_status(self):
        """Obtiene el estado actual del entrenamiento"""
        if self.training_mode and self.current_training:
            return {
                "status": "training",
                "profile": self.current_training["name"],
                "data_points": len(self.current_training["training_data"])
            }
        return {"status": "inactive"}

    def delete_profile(self, profile_name):
        """Elimina un perfil"""
        print(f"DEBUG: Intentando eliminar perfil: {profile_name}")  # Debug line
        if profile_name in self.profiles:
            del self.profiles[profile_name]
            if self.active_profile == profile_name:
                self.active_profile = None
            self.save_profiles()
            print(f"DEBUG: Perfil {profile_name} eliminado y cambios guardados")  # Debug line
            return f"Perfil {profile_name} eliminado exitosamente"
        return f"No se encontró el perfil {profile_name}"

    def save_profiles(self):
        """Guarda los perfiles en un archivo"""
        try:
            with open('profiles_data.json', 'w') as f:
                data = {
                    "profiles": self.profiles,
                    "active_profile": self.active_profile,
                    "training_mode": self.training_mode,
                    "current_training": self.current_training
                }
                json.dump(data, f, indent=2)
                print("DEBUG: Perfiles guardados correctamente")  # Debug line
        except Exception as e:
            print(f"Error guardando perfiles: {str(e)}")

    def load_profiles(self):
        """Carga los perfiles desde un archivo"""
        try:
            with open('profiles_data.json', 'r') as f:
                data = json.load(f)
                self.profiles = data.get("profiles", {})
                self.active_profile = data.get("active_profile")
                self.training_mode = data.get("training_mode", False)
                self.current_training = data.get("current_training")
                print("DEBUG: Perfiles cargados correctamente")  # Debug line
        except FileNotFoundError:
            print("DEBUG: No se encontró archivo de perfiles, iniciando nuevo")  # Debug line
            self.profiles = {}
            self.save_profiles()  # Crear el archivo si no existe
        except Exception as e:
            print(f"Error cargando perfiles: {str(e)}")

    