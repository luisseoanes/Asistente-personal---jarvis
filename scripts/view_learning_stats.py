"""
Script para ver estadísticas de aprendizaje de voz
"""
import sys
import os
import json
import io

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

# Agregar el directorio raíz al path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from jarvis.core.voice_learning import VoiceLearning

def main():
    print("="*60)
    print("Estadisticas de Aprendizaje de Voz")
    print("="*60)
    print()
    
    learning = VoiceLearning()
    stats = learning.get_stats()
    progress = learning.get_learning_progress()
    
    print(f"Progreso de aprendizaje: {progress}%")
    print()
    print("Estadisticas:")
    print(f"  Total de conversaciones: {stats.get('total_conversations', 0)}")
    print(f"  Comandos ejecutados: {stats.get('total_commands', 0)}")
    print(f"  Preguntas realizadas: {stats.get('total_questions', 0)}")
    print()
    
    # Mostrar correcciones aprendidas
    corrections = learning.corrections
    if corrections:
        print("Correcciones aprendidas:")
        for wrong, correct in list(corrections.items())[:10]:
            print(f"  '{wrong}' -> '{correct}'")
        if len(corrections) > 10:
            print(f"  ... y {len(corrections) - 10} mas")
    else:
        print("Aun no hay correcciones aprendidas.")
        print("El sistema aprendera automaticamente mientras lo uses.")
    print()
    
    # Mostrar patrones comunes
    patterns = learning.user_patterns
    if patterns.get("common_phrases"):
        print("Frases mas comunes:")
        for phrase, count in patterns["common_phrases"].most_common(5):
            print(f"  '{phrase}': {count} veces")
    print()
    
    print("="*60)
    print("El sistema mejora automaticamente con cada uso.")
    print("Mas conversaciones = mejor reconocimiento")
    print("="*60)

if __name__ == "__main__":
    main()

