# Estructura del Proyecto Jarvis

Este documento describe la organización del proyecto Jarvis.

## 📂 Estructura de Directorios

```
Jarvis/
│
├── jarvis/                          # Paquete principal de Python
│   ├── __init__.py                  # Exporta la clase Jarvis
│   └── core/                        # Módulos principales
│       ├── __init__.py              # Exporta todos los módulos core
│       ├── jarvis.py                # Clase principal que integra todo
│       ├── voice_recognition.py     # Reconocimiento de voz y detección de activación
│       ├── tts_engine.py            # Síntesis de voz (Text-to-Speech)
│       ├── llm_handler.py           # Manejo de LLaMA con Ollama
│       └── command_executor.py      # Ejecución de comandos del sistema
│
├── config/                          # Configuraciones
│   └── config.json                  # Configuración principal (wake word, modelo, etc.)
│
├── scripts/                         # Scripts auxiliares
│   └── check_setup.py               # Verificación de dependencias y configuración
│
├── main.py                          # Punto de entrada principal
├── requirements.txt                 # Dependencias de Python
├── README.md                        # Documentación principal
├── STRUCTURE.md                     # Este archivo
└── .gitignore                       # Archivos ignorados por Git
```

## 📦 Descripción de Componentes

### `jarvis/core/jarvis.py`
Clase principal que integra todos los componentes:
- Inicializa reconocimiento de voz, TTS, LLM y ejecutor de comandos
- Maneja el bucle principal de escucha
- Procesa comandos y preguntas

### `jarvis/core/voice_recognition.py`
- Detecta la palabra de activación "Oye Jarvis"
- Reconoce comandos de voz usando Google Speech Recognition
- Escucha continua en segundo plano

### `jarvis/core/tts_engine.py`
- Convierte texto a voz usando pyttsx3
- Configura voces en español
- Reproduce respuestas de Jarvis

### `jarvis/core/llm_handler.py`
- Se comunica con Ollama para usar LLaMA
- Maneja consultas conversacionales
- Detecta si un texto es un comando o pregunta

### `jarvis/core/command_executor.py`
- Ejecuta comandos del sistema
- Abre aplicaciones automáticamente (especialmente en Windows)
- Controla música en Spotify
- Busca aplicaciones en PATH, registro de Windows, etc.

### `config/config.json`
Configuración centralizada:
- Palabra de activación
- Modelo de LLaMA
- URL de Ollama
- Idioma
- Comandos personalizados (opcional)

### `scripts/check_setup.py`
Script de verificación que comprueba:
- Versión de Python
- Paquetes instalados
- Disponibilidad de Ollama
- Modelo descargado
- Micrófono disponible

## 🔄 Flujo de Ejecución

1. Usuario ejecuta `python main.py`
2. `main.py` importa y crea instancia de `Jarvis`
3. `Jarvis` inicializa todos los componentes
4. Se inicia escucha continua en segundo plano
5. Cuando se detecta "Oye Jarvis":
   - Se extrae el comando
   - Se determina si es comando o pregunta
   - Se ejecuta o se consulta a LLaMA
   - Se responde por voz

## 🎯 Principios de Diseño

1. **Modularidad**: Cada componente está separado y es independiente
2. **Configuración centralizada**: Todo en `config/config.json`
3. **Extensibilidad**: Fácil agregar nuevos comandos o funcionalidades
4. **Compatibilidad multiplataforma**: Funciona en Windows, Linux y macOS
5. **Código limpio**: Estructura clara y documentada

## 📝 Notas para Desarrolladores

- Para agregar un nuevo comando, modifica `command_executor.py`
- Para cambiar el modelo de LLM, edita `config/config.json`
- Para agregar nuevas funcionalidades, crea nuevos módulos en `jarvis/core/`
- Los imports usan rutas relativas desde el paquete `jarvis`

