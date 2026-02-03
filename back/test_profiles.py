# test_profiles.py

from profile_manager import ProfileManager
import json

def test_profile_system():
    manager = ProfileManager()
    
    print("\n=== Sistema de Perfiles de IA ===")
    
    # 1. Mostrar perfiles iniciales
    print("\n1. Perfiles Disponibles Inicialmente:")
    initial_profiles = manager.list_profiles()
    print(json.dumps(initial_profiles, indent=2))
    
    # 2. Crear nuevo perfil
    print("\n2. Creando Nuevo Perfil de Entrenamiento:")
    new_training = """
    Eres un experto en marketing digital que:
    1. Conoce todas las estrategias de redes sociales
    2. Puede crear planes de contenido
    3. Entiende análisis de métricas
    4. Sabe sobre SEO y SEM
    """
    
    manager.add_new_profile(
        "marketing_expert",
        instructions=new_training,
        initial_context={
            "especialidades": ["redes sociales", "SEO", "contenido"],
            "herramientas": ["Google Analytics", "Facebook Ads", "Instagram"]
        }
    )
    print("Perfil de marketing creado exitosamente")
    
    # 3. Mostrar perfiles actualizados
    print("\n3. Perfiles Disponibles Después de Añadir:")
    updated_profiles = manager.list_profiles()
    print(json.dumps(updated_profiles, indent=2))
    
    # 4. Activar perfil
    print("\n4. Activando Perfil de Marketing:")
    manager.set_active_profile("marketing_expert")
    context = manager.get_current_context()
    print("Perfil activo:", context["profile"])
    print("Contexto actual:", json.dumps(context["context"], indent=2))
    
    # 5. Desactivar perfil
    print("\n5. Desactivando Perfil:")
    result = manager.deactivate_profile()
    print(result)
    
    # 6. Verificar estado actual
    print("\n6. Estado Actual:")
    current_context = manager.get_current_context()
    print("Contexto actual:", "Ninguno" if current_context is None else current_context)
    
    # 7. Eliminar perfil
    print("\n7. Eliminando Perfil de Marketing:")
    manager.delete_profile("marketing_expert")
    final_profiles = manager.list_profiles()
    print("Perfiles restantes:", json.dumps(final_profiles, indent=2))

if __name__ == "__main__":
    test_profile_system()