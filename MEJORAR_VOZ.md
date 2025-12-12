# Cómo Mejorar la Voz de Jarvis

Guía para hacer que Jarvis suene más humano y menos robótico.

## 🎯 Opciones Disponibles

### Opción 1: Voces Neurales de Windows (Recomendado - Offline)

Windows 10/11 incluye voces neurales que suenan mucho más naturales.

**Cómo activar:**
1. Ve a Configuración de Windows → Hora e idioma → Voz
2. Descarga voces neurales en español si están disponibles
3. Jarvis las detectará automáticamente

**Configurar en Jarvis:**
```json
{
  "tts": {
    "engine": "auto",
    "voice_preference": "natural"
  }
}
```

### Opción 2: Google TTS (gTTS) - Más Natural (Requiere Internet)

gTTS usa voces de Google que suenan muy naturales, pero requiere conexión.

**Instalación:**
```bash
pip install gtts pygame
```

**Configurar:**
```json
{
  "tts": {
    "engine": "gtts",
    "voice_preference": "natural"
  }
}
```

**Ventajas:**
- ✅ Sonido muy natural
- ✅ Gratis
- ✅ Múltiples voces disponibles

**Desventajas:**
- ❌ Requiere Internet
- ❌ Puede tener latencia

### Opción 3: Optimizar pyttsx3 (Offline)

Mejora la configuración de pyttsx3 para sonar más natural.

**Configurar:**
```json
{
  "tts": {
    "engine": "pyttsx3",
    "voice_preference": "natural",
    "rate": 145,
    "volume": 0.95
  }
}
```

**Ajustes recomendados:**
- `rate: 145` - Velocidad más lenta = más natural
- `volume: 0.95` - Volumen alto
- Usar voces femeninas (Zira, Helena) - suenan más naturales

## 🔍 Ver Voces Disponibles

Lista todas las voces en tu sistema:
```bash
python scripts/list_voices.py
```

Este script:
- Muestra todas las voces disponibles
- Identifica voces neurales
- Te permite probar voces
- Da recomendaciones

## ⚙️ Configuración Actual

Edita `config/config.json`:

```json
{
  "tts": {
    "engine": "auto",           // "auto", "pyttsx3", o "gtts"
    "voice_preference": "natural",  // "natural" o "fast"
    "rate": 145,                // Velocidad (140-160 es natural)
    "volume": 0.95              // Volumen (0.0 a 1.0)
  }
}
```

## 🎨 Mejoras Implementadas

### 1. Detección Automática de Voces Neurales
- Busca y prioriza voces neurales automáticamente
- Las voces neurales suenan mucho más naturales

### 2. Selección Inteligente de Voces
- Prioriza voces femeninas (generalmente más naturales)
- Busca voces premium/enhanced
- Fallback inteligente

### 3. Configuración Optimizada
- Velocidad ajustada para sonido natural (145)
- Volumen optimizado
- Ajustes específicos por plataforma

### 4. Soporte Multi-Engine
- pyttsx3 (offline, básico)
- gTTS (online, muy natural)
- Auto-detección del mejor disponible

## 📊 Comparación de Opciones

| Opción | Naturalidad | Requiere Internet | Velocidad |
|--------|-------------|-------------------|-----------|
| Voces Neurales Windows | ⭐⭐⭐⭐⭐ | ❌ No | ⚡⚡⚡⚡⚡ |
| gTTS | ⭐⭐⭐⭐⭐ | ✅ Sí | ⚡⚡⚡ |
| pyttsx3 Optimizado | ⭐⭐⭐ | ❌ No | ⚡⚡⚡⚡⚡ |
| pyttsx3 Básico | ⭐⭐ | ❌ No | ⚡⚡⚡⚡⚡ |

## 🚀 Recomendación

**Para máximo naturalidad (requiere internet):**
```json
"tts": {
  "engine": "gtts",
  "voice_preference": "natural"
}
```

**Para naturalidad offline:**
```json
"tts": {
  "engine": "auto",
  "voice_preference": "natural"
}
```
(Usará voces neurales si están disponibles, sino pyttsx3 optimizado)

## 🔧 Instalación de Voces Neurales en Windows

1. Abre **Configuración** de Windows
2. Ve a **Hora e idioma** → **Voz**
3. En **Voces**, busca "Español (España)" o "Español (México)"
4. Descarga la versión **Neural** si está disponible
5. Reinicia Jarvis

## 💡 Tips

- **Velocidad más lenta = más natural**: 140-150 es ideal
- **Voces femeninas**: Generalmente suenan más naturales
- **Voces neurales**: Las mejores para sonido natural offline
- **gTTS**: La mejor opción si tienes internet

## 🎯 Próximos Pasos

1. Ejecuta: `python scripts/list_voices.py`
2. Prueba diferentes voces
3. Configura en `config/config.json`
4. Reinicia Jarvis

---

**¡Disfruta de una voz más natural!** 🎤

