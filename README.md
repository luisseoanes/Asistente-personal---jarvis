# Jarvis - Asistente de Voz Inteligente

Un asistente de voz para tu computadora similar a Alexa, completamente gratuito y que funciona offline.

## 🎯 Características

- ✅ Activación por voz: "Oye Jarvis"
- ✅ Conversaciones básicas usando LLaMA 1B (gratis, local)
- ✅ Control de aplicaciones por voz
- ✅ Control de música en Spotify
- ✅ Todo funciona offline (excepto reconocimiento de voz que usa Google API gratuita)
- ✅ Completamente gratuito

## 📋 Requisitos Previos

1. **Python 3.8 o superior**
2. **Ollama** - Para ejecutar LLaMA localmente
   - Descarga desde: https://ollama.com
   - Instala el modelo: `ollama pull llama3.2:1b`
3. **Micrófono** funcionando
4. **Conexión a Internet** (solo para reconocimiento de voz, que usa Google Speech Recognition API gratuita)

## 🚀 Instalación

1. **Clona o descarga este proyecto**

2. **Instala las dependencias de Python:**
   ```bash
   pip install -r requirements.txt
   ```

   **Nota para Windows (especialmente Python 3.13):** 
   
   **Método Automático (Recomendado):**
   ```bash
   python scripts/install_pyaudio.py
   ```
   Este script intentará instalar PyAudio automáticamente usando diferentes métodos.
   
   **Método Manual:**
   
   **Opción 1:** Descarga el wheel precompilado desde:
   https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
   
   Busca el archivo `.whl` que coincida con tu versión de Python (ej: `PyAudio‑0.2.14‑cp313‑cp313‑win_amd64.whl` para Python 3.13 64-bit) y luego:
   ```bash
   pip install ruta/al/archivo.whl
   ```
   
   **Opción 2:** Si tienes Anaconda/Miniconda:
   ```bash
   conda install -c conda-forge pyaudio
   ```
   
   **Opción 3:** Si usas Python 3.13 y ninguna opción funciona, considera usar Python 3.11 o 3.12 que tienen mejor soporte.
   
   ⚠️ **Nota:** `pipwin` no funciona con Python 3.13. El script automático debería funcionar, pero si no, usa los métodos manuales.
   
   Ver `INSTALL_PYAUDIO.md` para instrucciones detalladas.

3. **Instala Ollama:**
   - Ve a https://ollama.com
   - Descarga e instala Ollama
   - Abre una terminal y ejecuta:
     ```bash
     ollama pull llama3.2:1b
     ```
   - Asegúrate de que Ollama esté corriendo (debería iniciarse automáticamente)

## 📁 Estructura del Proyecto

```
Jarvis/
├── jarvis/                 # Paquete principal
│   ├── __init__.py
│   └── core/              # Módulos principales
│       ├── __init__.py
│       ├── jarvis.py      # Clase principal
│       ├── voice_recognition.py
│       ├── tts_engine.py
│       ├── llm_handler.py
│       └── command_executor.py
├── config/                # Configuraciones
│   └── config.json
├── scripts/               # Scripts auxiliares
│   └── check_setup.py
├── main.py               # Punto de entrada principal
├── requirements.txt
├── README.md
└── .gitignore
```

## 🎮 Uso

1. **Verifica la configuración (opcional):**
   ```bash
   python scripts/check_setup.py
   ```

2. **Inicia Jarvis:**
   ```bash
   python main.py
   ```

2. **Activa Jarvis diciendo:**
   - "Oye Jarvis" seguido de tu comando o pregunta

3. **Ejemplos de comandos:**

   **Abrir aplicaciones:**
   - "Oye Jarvis, abre Spotify"
   - "Oye Jarvis, abre Chrome"
   - "Oye Jarvis, abre el bloc de notas"
   - "Oye Jarvis, abre Discord" (cualquier aplicación instalada)
   - "Oye Jarvis, abre Visual Studio Code"
   - "Oye Jarvis, abre Excel"
   
   **Nota:** En Windows, Jarvis puede abrir automáticamente cualquier aplicación instalada sin necesidad de configuración previa. Busca la aplicación en el PATH del sistema, en el registro de Windows, o en las carpetas comunes de instalación.

   **Control de música:**
   - "Oye Jarvis, pon Spotify"
   - "Oye Jarvis, pon Bad Bunny"
   - "Oye Jarvis, reproduce música"
   
   **Control del sistema:**
   - "Oye Jarvis, sube el volumen"
   - "Oye Jarvis, baja el volumen a 50"
   - "Oye Jarvis, silencia el sistema"
   - "Oye Jarvis, activa el sonido"

   **Conversaciones:**
   - "Oye Jarvis, ¿qué tiempo hace?"
   - "Oye Jarvis, cuéntame un chiste"
   - "Oye Jarvis, ¿qué puedes hacer?"

4. **Para salir:** Presiona `Ctrl+C`

## ⚙️ Configuración

Puedes personalizar Jarvis editando `config/config.json`:

```json
{
  "wake_word": "oye jarvis",
  "llm_model": "llama3.2:1b",
  "ollama_url": "http://localhost:11434",
  "language": "es",
  "commands": {
    // Agrega tus propias aplicaciones aquí (opcional)
    // En Windows, Jarvis puede abrir aplicaciones automáticamente
    // sin necesidad de configurarlas aquí
  }
}
```

### Abrir Aplicaciones en Windows

**¡Buenas noticias!** En Windows, Jarvis puede abrir automáticamente cualquier aplicación instalada sin necesidad de configuración. Funciona de la siguiente manera:

1. **Primero** busca en aplicaciones pre-configuradas (si las hay en `config.json`)
2. **Luego** intenta abrir la aplicación usando:
   - El nombre del ejecutable si está en el PATH del sistema
   - Búsqueda en el registro de Windows
   - Búsqueda en carpetas comunes (Program Files, AppData, etc.)

**Ejemplos que funcionan automáticamente:**
- "Oye Jarvis, abre Discord"
- "Oye Jarvis, abre Steam"
- "Oye Jarvis, abre Visual Studio Code"
- "Oye Jarvis, abre Excel"
- "Oye Jarvis, abre Firefox"

Si una aplicación no se encuentra automáticamente, puedes agregarla manualmente en `config.json` con su ruta completa.

## 🔧 Solución de Problemas

### "Ollama no está disponible"
- Asegúrate de que Ollama esté instalado y corriendo
- Verifica que el modelo esté descargado: `ollama list`
- Si usas un puerto diferente, edita `ollama_url` en `config/config.json`

### "No se puede entender el audio"
- Verifica que tu micrófono esté funcionando
- Habla claramente y en un ambiente tranquilo
- Asegúrate de tener conexión a Internet (para reconocimiento de voz)

### "Error al instalar pyaudio"
- En Windows, usa `pipwin` o descarga el wheel manualmente
- En Linux: `sudo apt-get install portaudio19-dev python3-pyaudio`
- En Mac: `brew install portaudio`

### "No se abre Spotify"
- Verifica que Spotify esté instalado
- En Windows, puede que necesites agregar Spotify al PATH
- O edita `config/config.json` con la ruta exacta a Spotify

## 📝 Notas

- El reconocimiento de voz usa Google Speech Recognition API (gratis, pero requiere Internet)
- LLaMA 1B funciona completamente offline
- La síntesis de voz (TTS) funciona offline usando pyttsx3
- Para mejor rendimiento, usa un micrófono de buena calidad

## 🎨 Personalización

Puedes extender Jarvis agregando:
- Más comandos en `jarvis/core/command_executor.py`
- Nuevas aplicaciones en `config/config.json`
- Diferentes modelos de LLaMA (más grandes = mejor calidad pero más lento)

## 🏗️ Desarrollo

Para desarrollar o modificar Jarvis:

1. **Estructura modular:** Cada componente está en `jarvis/core/`
2. **Configuración centralizada:** Todo en `config/config.json`
3. **Scripts auxiliares:** Utilidades en `scripts/`
4. **Punto de entrada:** `main.py` es el archivo principal

### Importar Jarvis como módulo

```python
from jarvis import Jarvis

# Crear instancia con configuración personalizada
jarvis = Jarvis(config_path="ruta/a/config.json")
jarvis.run()
```

## 📄 Licencia

Este proyecto es de código abierto y gratuito para uso personal.

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Siéntete libre de mejorar Jarvis.

---

**¡Disfruta de tu asistente Jarvis!** 🎉

