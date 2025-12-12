"""
Script para probar la voz de Jarvis con gTTS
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

def main():
    print("="*60)
    print("Prueba de Voz - gTTS")
    print("="*60)
    print()
    
    try:
        from jarvis.core.tts_engine_advanced import AdvancedTTSEngine
        
        print("Inicializando motor TTS...")
        engine = AdvancedTTSEngine(engine_type="gtts", language="es", voice_preference="natural")
        
        if engine.engine != "gtts":
            print(f"[ERROR] No se pudo inicializar gTTS. Motor actual: {engine.engine}")
            print("[INFO] Intentando con pyttsx3...")
            engine = AdvancedTTSEngine(engine_type="pyttsx3", language="es", voice_preference="natural")
        
        print(f"[OK] Motor: {engine.engine_name}")
        print()
        
        # Textos de prueba
        test_texts = [
            "Hola, soy Jarvis. Esta es una prueba de voz con Google Text to Speech.",
            "Mi voz ahora suena mucho más natural y humana.",
            "¿Puedes notar la diferencia?",
        ]
        
        for i, text in enumerate(test_texts, 1):
            print(f"Prueba {i}/{len(test_texts)}: {text}")
            print("Reproduciendo...")
            engine.speak(text, async_mode=False)
            print("[OK] Completado")
            print()
        
        print("="*60)
        print("Prueba completada!")
        print("="*60)
        print()
        print("Si la voz suena bien, Jarvis usará gTTS automáticamente.")
        print("Si no tienes internet, Jarvis usará pyttsx3 como respaldo.")
        
    except ImportError as e:
        print(f"[ERROR] No se pudo importar: {e}")
        print("Instala las dependencias: pip install gtts pygame")
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

