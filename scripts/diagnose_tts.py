"""
Script de diagnóstico para problemas de TTS
"""
import sys
import os
import io

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_internet():
    """Prueba conexión a internet"""
    print("="*60)
    print("1. Verificando conexión a internet...")
    print("-"*60)
    try:
        import urllib.request
        urllib.request.urlopen('https://www.google.com', timeout=5)
        print("[OK] Conexión a internet: FUNCIONANDO")
        return True
    except Exception as e:
        print(f"[ERROR] Sin conexión a internet: {e}")
        return False

def test_gtts():
    """Prueba gTTS"""
    print("\n" + "="*60)
    print("2. Verificando gTTS...")
    print("-"*60)
    try:
        from gtts import gTTS
        print("[OK] gTTS importado correctamente")
        
        # Probar generar audio
        print("[INFO] Generando audio de prueba...")
        tts = gTTS(text="Prueba de voz", lang='es', slow=False)
        print("[OK] Audio generado correctamente")
        return True
    except ImportError as e:
        print(f"[ERROR] gTTS no instalado: {e}")
        print("[INFO] Instala con: pip install gtts")
        return False
    except Exception as e:
        print(f"[ERROR] Error al usar gTTS: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_pygame():
    """Prueba pygame"""
    print("\n" + "="*60)
    print("3. Verificando pygame...")
    print("-"*60)
    try:
        import pygame
        pygame.mixer.init()
        print("[OK] pygame importado e inicializado")
        print(f"[INFO] Versión pygame: {pygame.version.ver}")
        return True
    except ImportError as e:
        print(f"[ERROR] pygame no instalado: {e}")
        print("[INFO] Instala con: pip install pygame")
        return False
    except Exception as e:
        print(f"[ERROR] Error al inicializar pygame: {e}")
        return False

def test_advanced_engine():
    """Prueba el motor avanzado"""
    print("\n" + "="*60)
    print("4. Verificando motor TTS avanzado...")
    print("-"*60)
    try:
        from jarvis.core.tts_engine_advanced import AdvancedTTSEngine
        
        print("[INFO] Inicializando motor con gTTS...")
        engine = AdvancedTTSEngine(engine_type="gtts", language="es", voice_preference="natural")
        
        if engine.engine == "gtts":
            print("[OK] Motor gTTS inicializado correctamente")
            print(f"[INFO] Motor: {engine.engine_name}")
            
            # Probar reproducción
            print("\n[INFO] Probando reproducción...")
            test_text = "Esta es una prueba de voz"
            print(f"[INFO] Texto: '{test_text}'")
            engine.speak(test_text, async_mode=False)
            print("[OK] Reproducción completada")
            return True
        else:
            print(f"[WARN] Motor no es gTTS, es: {engine.engine}")
            if engine.engine == "pyttsx3":
                print("[INFO] Usando pyttsx3 como respaldo")
            return False
            
    except Exception as e:
        print(f"[ERROR] Error al probar motor avanzado: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_config():
    """Verifica configuración"""
    print("\n" + "="*60)
    print("5. Verificando configuración...")
    print("-"*60)
    try:
        import json
        config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "config.json")
        
        if os.path.exists(config_path):
            with open(config_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            tts_config = config.get("tts", {})
            engine = tts_config.get("engine", "auto")
            
            print(f"[INFO] Motor configurado: {engine}")
            print(f"[INFO] Preferencia de voz: {tts_config.get('voice_preference', 'natural')}")
            
            if engine == "gtts":
                print("[OK] Configuración correcta para gTTS")
            else:
                print(f"[WARN] Motor configurado es '{engine}', no 'gtts'")
                print("[INFO] Para usar gTTS, cambia en config.json: \"engine\": \"gtts\"")
            
            return True
        else:
            print(f"[ERROR] Archivo de configuración no encontrado: {config_path}")
            return False
    except Exception as e:
        print(f"[ERROR] Error al leer configuración: {e}")
        return False

def main():
    print("="*60)
    print("DIAGNÓSTICO DE TTS - Jarvis")
    print("="*60)
    print()
    
    results = {
        "internet": test_internet(),
        "gtts": test_gtts(),
        "pygame": test_pygame(),
        "engine": test_advanced_engine(),
        "config": test_config()
    }
    
    print("\n" + "="*60)
    print("RESUMEN")
    print("="*60)
    
    all_ok = all(results.values())
    
    for test, result in results.items():
        status = "[OK]" if result else "[ERROR]"
        print(f"{status} {test.upper()}: {'PASÓ' if result else 'FALLÓ'}")
    
    print()
    if all_ok:
        print("✅ Todos los tests pasaron. El TTS debería funcionar correctamente.")
    else:
        print("⚠️  Algunos tests fallaron. Revisa los errores arriba.")
        print("\nSoluciones comunes:")
        if not results["internet"]:
            print("  - Verifica tu conexión a internet")
        if not results["gtts"]:
            print("  - Instala gTTS: pip install gtts")
        if not results["pygame"]:
            print("  - Instala pygame: pip install pygame")
        if not results["config"]:
            print("  - Verifica que config/config.json exista y tenga 'engine': 'gtts'")
    
    print("="*60)

if __name__ == "__main__":
    main()

