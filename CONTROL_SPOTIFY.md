# 🎵 Control Total de Spotify - Jarvis

Jarvis ahora tiene **control completo** de Spotify. Puedes reproducir artistas, canciones, playlists, álbumes y controlar la reproducción con comandos de voz.

## 🎯 Comandos Disponibles

### Reproducir Contenido

**Artistas:**
- "Oye Jarvis, reproduce Bad Bunny"
- "Oye Jarvis, pon Drake"
- "Oye Jarvis, ponme The Weeknd"

**Canciones:**
- "Oye Jarvis, reproduce la canción Blinding Lights"
- "Oye Jarvis, pon la canción Shape of You"
- "Oye Jarvis, reproduce el tema Bohemian Rhapsody"

**Playlists:**
- "Oye Jarvis, reproduce mi playlist favorita"
- "Oye Jarvis, pon la playlist de workout"
- "Oye Jarvis, reproduce playlist Discover Weekly"

**Álbumes:**
- "Oye Jarvis, reproduce el álbum Un Verano Sin Ti"
- "Oye Jarvis, pon el disco After Hours"
- "Oye Jarvis, reproduce álbum Thriller"

### Control de Reproducción

**Pausar/Reanudar:**
- "Oye Jarvis, pausa"
- "Oye Jarvis, reproduce" (reanuda)
- "Oye Jarvis, continúa"

**Navegación:**
- "Oye Jarvis, siguiente"
- "Oye Jarvis, anterior"
- "Oye Jarvis, canción anterior"

**Modos:**
- "Oye Jarvis, aleatorio" (shuffle)
- "Oye Jarvis, repetir" (repeat)

## 🔧 Cómo Funciona

1. **Abre Spotify automáticamente** si no está abierto
2. **Busca** el contenido que solicitas
3. **Reproduce** automáticamente el primer resultado
4. **Controla** la reproducción con comandos de voz

## 📝 Ejemplos de Uso

```
Usuario: "Oye Jarvis, reproduce Bad Bunny"
Jarvis: "Reproduciendo Bad Bunny en Spotify"
→ Spotify busca y reproduce Bad Bunny

Usuario: "Oye Jarvis, pon mi playlist de gym"
Jarvis: "Reproduciendo mi playlist de gym en Spotify"
→ Spotify busca y reproduce la playlist

Usuario: "Oye Jarvis, siguiente"
Jarvis: "Siguiente canción"
→ Spotify pasa a la siguiente canción
```

## 🎨 Detección Inteligente

Jarvis detecta automáticamente el tipo de contenido:

- Si dices "playlist" → busca playlists
- Si dices "álbum" o "disco" → busca álbumes
- Si dices "canción" o "tema" → busca canciones
- Si no especificas → busca como artista (por defecto)

## ⚙️ Requisitos

- Spotify instalado y configurado
- Spotify debe estar abierto o se abrirá automáticamente
- Windows (usa atajos de teclado de Spotify)

## 🚀 Características

✅ **Búsqueda automática** - Busca y reproduce automáticamente
✅ **Detección de tipo** - Reconoce artistas, canciones, playlists, álbumes
✅ **Control completo** - Pausa, siguiente, anterior, shuffle, repeat
✅ **Apertura automática** - Abre Spotify si no está abierto
✅ **Manejo de errores** - Fallback si algo falla

## 💡 Tips

1. **Sé específico**: "reproduce Bad Bunny" es mejor que solo "Bad Bunny"
2. **Nombres completos**: "mi playlist favorita" funciona mejor que "playlist"
3. **Control rápido**: Usa "siguiente" y "anterior" para navegar rápidamente

## 🔍 Solución de Problemas

### "No se pudo abrir Spotify"
- Verifica que Spotify esté instalado
- Revisa la ruta en `config/config.json`

### "No reproduce"
- Asegúrate de que Spotify esté abierto
- Verifica que tengas conexión a internet
- Prueba abriendo Spotify manualmente primero

### "Busca pero no reproduce"
- Espera un momento después del comando
- Verifica que Spotify tenga resultados para tu búsqueda
- Intenta ser más específico en tu búsqueda

---

**¡Disfruta del control total de Spotify con tu voz!** 🎵🎤

