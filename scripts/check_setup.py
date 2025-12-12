"""
Script de verificación para comprobar que todo está configurado correctamente
"""
import sys
import os
import io

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Agregar el directorio raíz al path para importar jarvis
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def check_python_version():
    """Verifica la versión de Python"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"[OK] Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"[ERROR] Python {version.major}.{version.minor}.{version.micro} - Se requiere Python 3.8+")
        return False

def check_package(package_name, import_name=None):
    """Verifica si un paquete está instalado"""
    if import_name is None:
        import_name = package_name
    
    try:
        __import__(import_name)
        print(f"[OK] {package_name} - Instalado")
        return True
    except ImportError:
        print(f"[ERROR] {package_name} - No instalado (pip install {package_name})")
        return False

def check_ollama():
    """Verifica si Ollama está disponible"""
    try:
        import requests
        response = requests.get("http://localhost:11434/api/tags", timeout=2)
        if response.status_code == 200:
            print("[OK] Ollama - Corriendo")
            
            # Verificar modelo
            models = response.json().get("models", [])
            model_names = [m.get("name", "") for m in models]
            if "llama3.2:1b" in model_names:
                print("[OK] Modelo llama3.2:1b - Instalado")
            else:
                print("[WARN] Modelo llama3.2:1b - No instalado (ejecuta: ollama pull llama3.2:1b)")
            
            return True
        else:
            print("[ERROR] Ollama - No responde correctamente")
            return False
    except:
        print("[ERROR] Ollama - No disponible (instala desde https://ollama.com)")
        return False

def check_microphone():
    """Verifica si hay un micrófono disponible"""
    try:
        import speech_recognition as sr
        r = sr.Recognizer()
        mics = sr.Microphone.list_microphone_names()
        if mics:
            print(f"[OK] Microfono - Detectado ({len(mics)} dispositivo(s))")
            return True
        else:
            print("[WARN] Microfono - No se detectaron dispositivos")
            return False
    except Exception as e:
        print(f"[WARN] Microfono - Error al verificar: {e}")
        return False

def main():
    print("="*50)
    print("Verificación de configuración de Jarvis")
    print("="*50)
    print()
    
    checks = []
    
    # Verificar Python
    checks.append(check_python_version())
    print()
    
    # Verificar paquetes
    print("Verificando paquetes Python...")
    packages = [
        ("speechrecognition", "speech_recognition"),
        ("pyaudio", "pyaudio"),
        ("pyttsx3", "pyttsx3"),
        ("pyautogui", "pyautogui"),
        ("requests", "requests"),
    ]
    
    for package, import_name in packages:
        checks.append(check_package(package, import_name))
    print()
    
    # Verificar Ollama
    print("Verificando Ollama...")
    checks.append(check_ollama())
    print()
    
    # Verificar micrófono
    print("Verificando hardware...")
    checks.append(check_microphone())
    print()
    
    # Resumen
    print("="*50)
    if all(checks):
        print("[OK] Todo esta configurado correctamente!")
        print("Puedes ejecutar: python main.py")
    else:
        print("[WARN] Hay algunos problemas. Revisa los mensajes arriba.")
        print("Consulta el README.md para mas informacion.")
    print("="*50)

if __name__ == "__main__":
    main()

