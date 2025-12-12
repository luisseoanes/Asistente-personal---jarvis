# Sistema de Aprendizaje Adaptativo - Jarvis

Jarvis ahora aprende de tus conversaciones para mejorar progresivamente el reconocimiento de voz.

## 🧠 Cómo Funciona

### 1. Guardado Automático de Conversaciones
- Cada interacción se guarda en `cache/voice_history.json`
- Se almacena: texto reconocido, tipo de comando, éxito/fallo
- Historial de hasta 1000 conversaciones

### 2. Corrección Automática
El sistema aprende de patrones comunes:
- **Errores de reconocimiento**: Si dices "oí jarvis" y funciona, aprende que es "oye jarvis"
- **Variaciones de comandos**: Aprende tus formas de decir cosas
- **Correcciones manuales**: Si corriges algo, lo recuerda

### 3. Mejora Progresiva
- **Más uso = mejor reconocimiento**
- Aprende tu acento y forma de hablar
- Corrige automáticamente errores comunes
- Reconoce variaciones de la palabra de activación

## 📊 Estadísticas de Aprendizaje

Ver tu progreso:
```bash
python scripts/view_learning_stats.py
```

Muestra:
- Progreso de aprendizaje (%)
- Total de conversaciones
- Correcciones aprendidas
- Frases más comunes

## 🎯 Mejoras Automáticas

### Correcciones Aprendidas
El sistema aprende automáticamente:
- "oí jarvis" → "oye jarvis"
- "oy jarvis" → "oye jarvis"
- "búsca me" → "búscame"
- Y muchas más según tu uso

### Variaciones de Wake Word
Reconoce automáticamente:
- "oye jarvis"
- "oí jarvis"
- "oy jarvis"
- "oí jarvis"

### Patrones de Uso
Aprende:
- Tus frases más comunes
- Formas preferidas de dar comandos
- Contexto de tus preguntas

## 📈 Progreso de Aprendizaje

El sistema calcula progreso basado en:
- Número de conversaciones (más = mejor)
- Correcciones aprendidas
- Patrones identificados

**Progreso 0-25%**: Sistema básico
**Progreso 25-50%**: Aprendiendo tus patrones
**Progreso 50-75%**: Buen reconocimiento
**Progreso 75-100%**: Reconocimiento optimizado para ti

## 🔧 Configuración

### Cambiar TTL del Historial
Por defecto guarda 1000 conversaciones. Para cambiar:
- Edita `jarvis/core/voice_learning.py`
- Cambia el límite en `add_conversation()`

### Limpiar Historial
Si quieres empezar de nuevo:
```bash
# Elimina el archivo de historial
del cache\voice_history.json
```

## 💡 Consejos para Mejor Aprendizaje

1. **Usa Jarvis regularmente**: Más conversaciones = mejor aprendizaje
2. **Sé consistente**: Usa comandos similares para que aprenda patrones
3. **No te preocupes por errores**: El sistema aprende de ellos
4. **Revisa estadísticas**: Usa `view_learning_stats.py` para ver progreso

## 🎨 Características

- **Aprendizaje automático**: Sin configuración necesaria
- **Corrección en tiempo real**: Corrige mientras hablas
- **Persistente**: El aprendizaje se guarda entre sesiones
- **Privado**: Todo se guarda localmente, nada se envía a servidores

## 📝 Ejemplo de Uso

1. **Primera vez**: "Oye Jarvis, abre Spotify"
   - Sistema reconoce: "oí jarvis abre spotify"
   - Aprende la corrección

2. **Segunda vez**: "Oye Jarvis, abre Spotify"
   - Sistema reconoce: "oí jarvis abre spotify"
   - **Corrige automáticamente** a "oye jarvis abre spotify"
   - Funciona correctamente

3. **Después de 50+ conversaciones**:
   - El sistema entiende mejor tu voz
   - Corrige errores automáticamente
   - Reconoce variaciones de comandos

## 🔍 Archivos

- `jarvis/core/voice_learning.py` - Motor de aprendizaje
- `cache/voice_history.json` - Historial de conversaciones
- `scripts/view_learning_stats.py` - Ver estadísticas

---

**¡Jarvis mejora cada vez que lo usas!** 🚀

