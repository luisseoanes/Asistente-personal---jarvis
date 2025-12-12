"""
Script para listar y probar voces disponibles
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
    print("Lista de Voces Disponibles")
    print("="*60)
    print()
    
    try:
        import pyttsx3
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        
        print(f"Total de voces: {len(voices)}")
        print()
        
        # Categorizar voces
        spanish_voices = []
        neural_voices = []
        other_voices = []
        
        for voice in voices:
            name_lower = voice.name.lower()
            is_spanish = any(kw in name_lower for kw in [
                'spanish', 'español', 'españa', 'mexico', 'méxico', 'latino'
            ])
            is_neural = 'neural' in name_lower
            
            if is_neural and is_spanish:
                neural_voices.append(voice)
            elif is_spanish:
                spanish_voices.append(voice)
            else:
                other_voices.append(voice)
        
        # Mostrar voces neurales (más naturales)
        if neural_voices:
            print("🎯 VOCES NEURALES (Más Naturales - Recomendadas):")
            print("-" * 60)
            for i, voice in enumerate(neural_voices, 1):
                print(f"  {i}. {voice.name}")
                print(f"     ID: {voice.id}")
            print()
        
        # Mostrar otras voces en español
        if spanish_voices:
            print("🇪🇸 Otras Voces en Español:")
            print("-" * 60)
            for i, voice in enumerate(spanish_voices, 1):
                is_female = any(kw in voice.name.lower() for kw in ['zira', 'helena', 'female', 'diana'])
                marker = " (Femenina - Más natural)" if is_female else ""
                print(f"  {i}. {voice.name}{marker}")
            print()
        
        # Opción para probar voces
        if spanish_voices or neural_voices:
            print("="*60)
            response = input("¿Deseas probar una voz? (s/n): ")
            if response.lower() == 's':
                all_spanish = neural_voices + spanish_voices
                print("\nSelecciona una voz para probar:")
                for i, voice in enumerate(all_spanish[:10], 1):
                    print(f"  {i}. {voice.name}")
                
                try:
                    choice = int(input("\nNúmero de voz (1-{}): ".format(min(10, len(all_spanish)))))
                    if 1 <= choice <= len(all_spanish):
                        selected = all_spanish[choice - 1]
                        engine.setProperty('voice', selected.id)
                        engine.setProperty('rate', 145)  # Velocidad natural
                        engine.setProperty('volume', 0.95)
                        
                        test_text = "Hola, esta es una prueba de voz. ¿Cómo sueno?"
                        print(f"\nProbando: {selected.name}")
                        print(f"Texto: '{test_text}'")
                        engine.say(test_text)
                        engine.runAndWait()
                        print("\n[OK] Prueba completada")
                    else:
                        print("[ERROR] Número inválido")
                except ValueError:
                    print("[ERROR] Debe ser un número")
                except Exception as e:
                    print(f"[ERROR] {e}")
        
        # Mostrar otras voces
        if other_voices:
            print("\n🌍 Otras Voces Disponibles:")
            print("-" * 60)
            for i, voice in enumerate(other_voices[:10], 1):
                print(f"  {i}. {voice.name}")
            if len(other_voices) > 10:
                print(f"  ... y {len(other_voices) - 10} más")
        
        print("\n" + "="*60)
        print("Recomendaciones:")
        print("="*60)
        if neural_voices:
            print("✅ Usa voces NEURALES para el sonido más natural")
            print("   Configura en config.json: \"voice_preference\": \"natural\"")
        elif spanish_voices:
            print("✅ Usa voces femeninas (Zira, Helena) para sonido más natural")
        print("\nPara usar gTTS (más natural pero requiere internet):")
        print("  1. pip install gtts pygame")
        print("  2. En config.json: \"engine\": \"gtts\"")
        print("="*60)
        
    except ImportError:
        print("[ERROR] pyttsx3 no está instalado")
        print("Instala con: pip install pyttsx3")
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

