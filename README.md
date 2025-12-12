# 🎙️ Jarvis - Asistente de Voz Inteligente

Un asistente de voz completo para tu computadora, similar a Alexa, **completamente gratuito** y con capacidades avanzadas de ciencia de datos. Funciona offline y aprende de tus interacciones.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

---

## ✨ Características Principales

### 🎯 Funcionalidades Básicas
- ✅ **Activación por voz**: "Oye Jarvis"
- ✅ **Conversaciones inteligentes** usando LLaMA 1B (gratis, local, offline)
- ✅ **Voz natural** con gTTS (Google Text-to-Speech) o pyttsx3 como respaldo
- ✅ **Aprendizaje adaptativo** - Mejora el reconocimiento de voz con el tiempo
- ✅ **Cache de respuestas** - Respuestas más rápidas para consultas repetidas
- ✅ **Logging profesional** - Sistema completo de logs con rotación

### 🎵 Control Total de Spotify
- ✅ **Reproducir artistas**: "Oye Jarvis, pon Bad Bunny"
- ✅ **Reproducir canciones**: "Oye Jarvis, reproduce Despacito"
- ✅ **Reproducir playlists**: "Oye Jarvis, pon mi playlist de workout"
- ✅ **Reproducir álbumes**: "Oye Jarvis, reproduce el álbum de Shakira"
- ✅ **Control de reproducción**: Pausar, siguiente, anterior, shuffle, repetir
- ✅ **Búsqueda inteligente** - Encuentra y reproduce automáticamente

### 💻 Control de Aplicaciones
- ✅ **Abrir cualquier aplicación** en Windows automáticamente
- ✅ **Apertura rápida** de Obsidian, Edge, VS Code, Spotify (configurables)
- ✅ **Búsqueda inteligente** en PATH, registro de Windows y carpetas comunes
- ✅ **Cache de rutas** - Apertura más rápida de aplicaciones usadas frecuentemente

### 🎓 Funcionalidades de Ciencia de Datos
- ✅ **Análisis automático de CSVs**: "Oye Jarvis, analiza este CSV"
- ✅ **Listar archivos de datos**: "Oye Jarvis, lista archivos de datos"
- ✅ **Información de columnas**: "Oye Jarvis, información de la columna edad"
- ✅ **Ejecutar scripts Python**: "Oye Jarvis, ejecuta mi script de análisis"
- ✅ **Abrir Jupyter**: "Oye Jarvis, abre Jupyter" o "Oye Jarvis, abre mi notebook"
- ✅ **Gestión de entornos virtuales**: "Oye Jarvis, activa mi entorno de datos"
- ✅ **Búsqueda de datasets**: "Oye Jarvis, busca datasets de machine learning"
- ✅ **Cálculos rápidos**: "Oye Jarvis, calcula 125 * 34"
- ✅ **Documentación rápida**: "Oye Jarvis, documentación de pandas"
- ✅ **Monitoreo de recursos**: "Oye Jarvis, cuánta RAM estoy usando"

### ⏰ Recordatorios y Alarmas
- ✅ **Recordatorios por tiempo**: "Oye Jarvis, recuérdame en 30 minutos revisar el modelo"
- ✅ **Recordatorios por hora**: "Oye Jarvis, recuérdame a las 3pm revisar el modelo"
- ✅ **Listar recordatorios**: "Oye Jarvis, qué recordatorios tengo"
- ✅ **Notificaciones por voz** - Jarvis te avisa cuando es momento

### 🔊 Control del Sistema
- ✅ **Control de volumen**: Subir, bajar, silenciar, activar
- ✅ **Volumen específico**: "Oye Jarvis, volumen a 50"
- ✅ **Búsqueda web**: "Oye Jarvis, búscame información sobre Python"

### 🧠 Inteligencia y Aprendizaje
- ✅ **Aprendizaje adaptativo de voz** - Aprende de tus correcciones
- ✅ **Cache inteligente** - Respuestas más rápidas
- ✅ **Historial de conversaciones** - Mejora progresivamente
- ✅ **Detección inteligente de comandos** - Distingue entre preguntas y comandos

---

## 📋 Requisitos Previos

1. **Python 3.8 o superior** (recomendado 3.11 o 3.12)
2. **Ollama** - Para ejecutar LLaMA localmente
   - Descarga desde: https://ollama.com
   - Instala el modelo: `ollama pull llama3.2:1b`
3. **Micrófono** funcionando
4. **Conexión a Internet** (opcional, solo para reconocimiento de voz y gTTS)

---

## 🚀 Instalación Rápida

### 1. Clonar o descargar el proyecto

```bash
git clone <tu-repositorio>
cd Jarvis
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Instalar PyAudio (Windows)

**Método Automático (Recomendado):**
```bash
python scripts/install_pyaudio.py
```

Este script intentará instalar PyAudio automáticamente usando diferentes métodos.

**Método Manual:**
- Descarga el wheel desde: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
- Busca el archivo `.whl` para tu versión de Python
- Instala: `pip install ruta/al/archivo.whl`

**Nota:** `pipwin` no funciona con Python 3.13. El script automático debería funcionar.

### 4. Instalar Ollama

1. Ve a https://ollama.com
2. Descarga e instala Ollama
3. Abre una terminal y ejecuta:
   ```bash
   ollama pull llama3.2:1b
   ```
4. Asegúrate de que Ollama esté corriendo

### 5. Verificar instalación (Opcional)

```bash
python scripts/check_setup.py
```

---

## 🎮 Uso

### Iniciar Jarvis

```bash
python main.py
```

Jarvis se activará y dirá: *"Hola, soy Jarvis. Estoy listo para ayudarte."*

### Activar Jarvis

Di: **"Oye Jarvis"** seguido de tu comando o pregunta.

---

## 📖 Ejemplos de Comandos

### 🎵 Control de Spotify

```bash
# Reproducir artistas
"Oye Jarvis, pon Bad Bunny"
"Oye Jarvis, reproduce Shakira"
"Oye Jarvis, ponme Kaleth Morales"

# Reproducir canciones específicas
"Oye Jarvis, reproduce Despacito"
"Oye Jarvis, ponme la canción de Luis Fonsi"

# Reproducir playlists
"Oye Jarvis, pon mi playlist de workout"
"Oye Jarvis, reproduce mi playlist favorita"

# Reproducir álbumes
"Oye Jarvis, reproduce el álbum de Bad Bunny"
"Oye Jarvis, pon el álbum Un Verano Sin Ti"

# Control de reproducción
"Oye Jarvis, pausa Spotify"
"Oye Jarvis, siguiente canción"
"Oye Jarvis, canción anterior"
"Oye Jarvis, activa shuffle"
"Oye Jarvis, repite esta canción"
```

### 💻 Abrir Aplicaciones

```bash
# Aplicaciones comunes
"Oye Jarvis, abre Spotify"
"Oye Jarvis, abre Chrome"
"Oye Jarvis, abre Visual Studio Code"
"Oye Jarvis, abre Obsidian"
"Oye Jarvis, abre Microsoft Edge"

# Cualquier aplicación en Windows
"Oye Jarvis, abre Discord"
"Oye Jarvis, abre Excel"
"Oye Jarvis, abre Steam"
"Oye Jarvis, abre el bloc de notas"
```

**Nota:** En Windows, Jarvis puede abrir automáticamente cualquier aplicación instalada sin necesidad de configuración previa.

### 🎓 Ciencia de Datos

```bash
# Análisis de datos
"Oye Jarvis, analiza este CSV"
"Oye Jarvis, analiza datos.csv"
"Oye Jarvis, lista archivos de datos"
"Oye Jarvis, información de la columna edad en datos.csv"

# Ejecutar scripts
"Oye Jarvis, ejecuta mi script de análisis"
"Oye Jarvis, corre analisis_datos.py"

# Jupyter
"Oye Jarvis, abre Jupyter"
"Oye Jarvis, abre mi notebook de pandas"
"Oye Jarvis, abre Jupyter Lab"

# Entornos virtuales
"Oye Jarvis, activa mi entorno de datos"
"Oye Jarvis, activa venv"

# Búsqueda de datasets
"Oye Jarvis, busca datasets de machine learning"
"Oye Jarvis, encuentra datasets sobre clima"

# Cálculos
"Oye Jarvis, calcula 125 * 34"
"Oye Jarvis, cuánto es 450 / 15"

# Documentación
"Oye Jarvis, documentación de pandas"
"Oye Jarvis, documentación de sklearn"
"Oye Jarvis, documentación de numpy"

# Recursos del sistema
"Oye Jarvis, cuánta RAM estoy usando"
"Oye Jarvis, qué procesos consumen más CPU"
```

### ⏰ Recordatorios

```bash
# Recordatorios en minutos
"Oye Jarvis, recuérdame en 30 minutos revisar el modelo"
"Oye Jarvis, recuérdame en 15 minutos hacer commit"

# Recordatorios por hora
"Oye Jarvis, recuérdame a las 3pm revisar el modelo"
"Oye Jarvis, recuérdame a las 2:30pm hacer backup"

# Listar recordatorios
"Oye Jarvis, qué recordatorios tengo"
"Oye Jarvis, lista recordatorios"
```

### 🔊 Control del Sistema

```bash
# Volumen
"Oye Jarvis, sube el volumen"
"Oye Jarvis, baja el volumen"
"Oye Jarvis, volumen a 50"
"Oye Jarvis, silencia el sistema"
"Oye Jarvis, activa el sonido"

# Búsqueda web
"Oye Jarvis, búscame información sobre Python"
"Oye Jarvis, busca machine learning en internet"
"Oye Jarvis, encuentra tutoriales de pandas"
```

### 💬 Conversaciones

```bash
# Preguntas generales
"Oye Jarvis, ¿qué es un dataframe?"
"Oye Jarvis, explícame gradient descent"
"Oye Jarvis, diferencia entre overfitting y underfitting"
"Oye Jarvis, cuéntame un chiste"
"Oye Jarvis, ¿qué puedes hacer?"
```

---

## ⚙️ Configuración

Puedes personalizar Jarvis editando `config/config.json`:

```json
{
  "wake_word": "oye jarvis",
  "llm_model": "llama3.2:1b",
  "ollama_url": "http://localhost:11434",
  "language": "es",
  "logging": {
    "enabled": true,
    "level": "INFO",
    "verbose": false,
    "log_dir": "logs"
  },
  "tts": {
    "engine": "gtts",
    "voice_preference": "natural",
    "rate": 145,
    "volume": 0.95
  },
  "commands": {
    "spotify": {
      "paths": {
        "windows": "C:\\ruta\\a\\Spotify.exe",
        "linux": "spotify",
        "darwin": "open -a Spotify"
      },
      "keywords": ["spotify", "música"]
    }
  }
}
```

### Opciones de TTS

- **`engine`**: `"gtts"` (voz natural, requiere internet), `"pyttsx3"` (offline), `"auto"` (intenta gTTS primero)
- **`voice_preference`**: `"natural"` (prioriza voces neurales/femeninas), `"fast"` (cualquier voz disponible)

### Agregar Aplicaciones

Puedes agregar aplicaciones personalizadas en `config.json`:

```json
{
  "commands": {
    "mi_app": {
      "paths": {
        "windows": "C:\\ruta\\a\\mi_app.exe",
        "linux": "mi-app",
        "darwin": "open -a 'Mi App'"
      },
      "keywords": ["mi app", "aplicación"]
    }
  }
}
```

---

## 📁 Estructura del Proyecto

```
Jarvis/
├── jarvis/                    # Paquete principal
│   ├── __init__.py
│   └── core/                  # Módulos principales
│       ├── jarvis.py          # Clase principal
│       ├── voice_recognition.py    # Reconocimiento de voz
│       ├── tts_engine.py           # TTS básico
│       ├── tts_engine_advanced.py  # TTS avanzado (gTTS)
│       ├── llm_handler.py          # Manejo de LLaMA
│       ├── command_executor.py      # Ejecución de comandos
│       ├── spotify_control.py      # Control de Spotify
│       ├── system_control.py       # Control del sistema
│       ├── data_science_helper.py  # Helper de ciencia de datos
│       ├── data_analyzer.py        # Análisis de datos
│       ├── reminder_system.py      # Sistema de recordatorios
│       ├── voice_learning.py       # Aprendizaje adaptativo
│       ├── response_cache.py        # Cache de respuestas
│       └── logger.py               # Sistema de logging
├── config/                    # Configuraciones
│   └── config.json
├── scripts/                   # Scripts auxiliares
│   ├── check_setup.py         # Verificar instalación
│   ├── install_pyaudio.py     # Instalar PyAudio
│   ├── find_spotify_path.py   # Encontrar Spotify
│   ├── find_app_paths.py      # Encontrar aplicaciones
│   ├── list_voices.py         # Listar voces TTS
│   ├── test_voice.py          # Probar voz
│   ├── diagnose_tts.py        # Diagnosticar TTS
│   └── view_learning_stats.py # Estadísticas de aprendizaje
├── cache/                     # Cache y datos
│   ├── responses.json         # Cache de respuestas
│   └── voice_history.json     # Historial de voz
├── logs/                      # Logs del sistema
├── main.py                    # Punto de entrada
├── requirements.txt           # Dependencias
└── README.md                  # Este archivo
```

---

## 🔧 Solución de Problemas

### "Ollama no está disponible"
- Asegúrate de que Ollama esté instalado y corriendo
- Verifica que el modelo esté descargado: `ollama list`
- Si usas un puerto diferente, edita `ollama_url` en `config/config.json`

### "No se puede entender el audio"
- Verifica que tu micrófono esté funcionando
- Habla claramente y en un ambiente tranquilo
- Asegúrate de tener conexión a Internet (para reconocimiento de voz)
- El sistema de aprendizaje adaptativo mejorará con el tiempo

### "Error al instalar pyaudio"
- En Windows, usa el script automático: `python scripts/install_pyaudio.py`
- En Linux: `sudo apt-get install portaudio19-dev python3-pyaudio`
- En Mac: `brew install portaudio`

### "No se abre Spotify"
- Verifica que Spotify esté instalado
- Ejecuta: `python scripts/find_spotify_path.py` para encontrar la ruta
- Agrega la ruta en `config/config.json`

### "Jarvis no habla / Voz robótica"
- Verifica tu conexión a Internet (para gTTS)
- Ejecuta: `python scripts/diagnose_tts.py` para diagnosticar
- Prueba diferentes voces: `python scripts/list_voices.py`
- Ajusta `tts.engine` en `config.json` a `"gtts"` para voz natural

### "No analiza CSVs"
- Instala pandas: `pip install pandas openpyxl`
- Verifica que el archivo CSV esté en el directorio del proyecto o en `data/`

---

## 📝 Notas Importantes

### Reconocimiento de Voz
- Usa Google Speech Recognition API (gratis, pero requiere Internet)
- El sistema de aprendizaje adaptativo mejora el reconocimiento con el tiempo
- Las conversaciones se guardan en `cache/voice_history.json`

### LLaMA (Modelo de Lenguaje)
- LLaMA 1B funciona completamente offline
- Respuestas se cachean para mayor velocidad
- Puedes cambiar el modelo en `config.json`

### Text-to-Speech (TTS)
- **gTTS** (Google): Voz natural, requiere Internet
- **pyttsx3**: Offline, voz más robótica pero funcional
- Modo automático intenta gTTS primero, luego pyttsx3

### Privacidad
- Todo funciona localmente (excepto reconocimiento de voz y gTTS)
- Las conversaciones se guardan localmente para aprendizaje
- No se envían datos a servidores externos (excepto Google para reconocimiento de voz)

---

## 🎨 Personalización Avanzada

### Extender Jarvis

Puedes agregar nuevas funcionalidades:

1. **Nuevos comandos**: Edita `jarvis/core/command_executor.py`
2. **Nuevas aplicaciones**: Agrega en `config/config.json`
3. **Nuevos modelos LLM**: Cambia `llm_model` en `config.json`
4. **Nuevas funcionalidades de DS**: Extiende `data_science_helper.py`

### Importar Jarvis como módulo

```python
from jarvis import Jarvis

# Crear instancia con configuración personalizada
jarvis = Jarvis(config_path="ruta/a/config.json")
jarvis.run()
```

---

## 🚀 Próximas Mejoras

- 📊 Visualizaciones automáticas de datos
- 🔍 Análisis exploratorio automático (EDA)
- 🧹 Limpieza automática de datos
- 💾 Consultas a bases de datos
- 🤖 Generación de código con LLM
- 🧠 Análisis de modelos ML
- 📦 Control de Git
- 📈 Análisis estadístico avanzado

---

## 📄 Licencia

Este proyecto es de código abierto y gratuito para uso personal.

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Siéntete libre de mejorar Jarvis.

---

## ⭐ Características Destacadas

### 🎯 ¿Por qué Jarvis es especial?

1. **Completamente Gratuito** - Sin costos ocultos, sin suscripciones
2. **Offline** - Funciona sin Internet (excepto reconocimiento de voz)
3. **Aprendizaje Adaptativo** - Mejora con el tiempo
4. **Voz Natural** - Usa gTTS para una experiencia más humana
5. **Ciencia de Datos** - Funcionalidades específicas para estudiantes de DS
6. **Control Total** - Control completo de Spotify, aplicaciones y sistema
7. **Modular** - Fácil de extender y personalizar
8. **Profesional** - Sistema de logging, cache, y estructura organizada

---

**¡Disfruta de tu asistente Jarvis!** 🎉

*¿Tienes preguntas o sugerencias? Abre un issue o contribuye al proyecto.*
