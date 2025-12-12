#!/usr/bin/env python3
"""
Jarvis - Asistente de Voz Inteligente
Punto de entrada principal del programa
"""
import sys
import os

# Agregar el directorio actual al path para importar jarvis
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from jarvis import Jarvis

def main():
    """Función principal"""
    try:
        jarvis = Jarvis()
        jarvis.run()
    except KeyboardInterrupt:
        print("\n\n👋 Cerrando Jarvis...")
        sys.exit(0)
    except Exception as e:
        print(f"Error fatal: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

