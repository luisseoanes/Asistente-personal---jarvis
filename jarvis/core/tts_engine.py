"""
Módulo para síntesis de voz (Text-to-Speech)
Mejorado para voces más naturales
"""
import pyttsx3
import threading
import queue
import platform

class TTSEngine:
    def __init__(self, language="es", engine_type="auto", voice_preference="natural"):
        """
        Inicializa el motor TTS
        
        Args:
            language: Idioma ("es", "en", etc.)
            engine_type: "pyttsx3", "gtts", o "auto"
            voice_preference: "natural" (prioriza voces naturales) o "fast"
        """
        self.language = language
        self.engine_type = engine_type
        self.voice_preference = voice_preference
        
        try:
            # Intentar usar motor avanzado si está disponible (gTTS o auto)
            if engine_type == "auto" or engine_type == "gtts":
                try:
                    from jarvis.core.tts_engine_advanced import AdvancedTTSEngine
                    self.advanced_engine = AdvancedTTSEngine(
                        engine_type=engine_type, 
                        language=language,
                        voice_preference=voice_preference
                    )
                    if self.advanced_engine.engine:
                        self.use_advanced = True
                        print(f"[OK] Usando motor TTS: {self.advanced_engine.engine_name}")
                        return
                except Exception as e:
                    print(f"[INFO] Motor avanzado no disponible, usando pyttsx3: {e}")
                    import traceback
                    traceback.print_exc()
                    pass
            
            # Fallback a pyttsx3 básico
            self.use_advanced = False
            self.engine = pyttsx3.init()
            self.setup_voice(language)
            self._is_speaking = False
            self._speak_queue = queue.Queue()
        except Exception as e:
            print(f"Error al inicializar TTS: {e}")
            self.engine = None
            self.use_advanced = False
    
    def setup_voice(self, language="es"):
        """Configura la voz según el idioma - Optimizado para sonido más natural"""
        voices = self.engine.getProperty('voices')
        
        # Buscar voz en español
        if language == "es":
            spanish_voices = []
            neural_voices = []  # Voces neurales (Windows 10+ - más naturales)
            premium_voices = []  # Voces premium/naturales
            
            for voice in voices:
                voice_name_lower = voice.name.lower()
                
                # Verificar si es español
                is_spanish = any(keyword in voice_name_lower for keyword in [
                    'spanish', 'español', 'españa', 'mexico', 'méxico', 'latino'
                ])
                
                if is_spanish:
                    spanish_voices.append(voice)
                    
                    # Buscar voces neurales (Windows 10+)
                    if any(kw in voice_name_lower for kw in ['neural', 'zira', 'helena']):
                        neural_voices.append(voice)
                    
                    # Buscar voces premium/naturales
                    if any(kw in voice_name_lower for kw in ['premium', 'natural', 'enhanced']):
                        premium_voices.append(voice)
            
            # Prioridad: Neural > Premium > Femenina > Cualquier español
            selected_voice = None
            
            if neural_voices and self.voice_preference == "natural":
                selected_voice = neural_voices[0]
                print(f"Voz seleccionada (NEURAL - Más natural): {selected_voice.name}")
            elif premium_voices:
                selected_voice = premium_voices[0]
                print(f"Voz seleccionada (PREMIUM): {selected_voice.name}")
            elif spanish_voices:
                # Preferir voces femeninas (generalmente más naturales)
                female_voices = [v for v in spanish_voices if any(
                    kw in v.name.lower() for kw in ['zira', 'helena', 'female', 'femenina', 'diana']
                )]
                if female_voices:
                    selected_voice = female_voices[0]
                    print(f"Voz seleccionada: {selected_voice.name}")
                else:
                    selected_voice = spanish_voices[0]
                    print(f"Voz seleccionada: {selected_voice.name}")
            
            if selected_voice:
                self.engine.setProperty('voice', selected_voice.id)
            else:
                print("⚠️  No se encontró voz en español. Usando voz predeterminada.")
                print("Voces disponibles:")
                for i, voice in enumerate(voices[:10]):
                    print(f"  {i+1}. {voice.name}")
        
        # Configuración optimizada para sonido más natural
        # Velocidad más lenta = más natural (140-150 es ideal)
        self.engine.setProperty('rate', 145)  # Más lento para sonar más natural
        
        # Volumen alto
        self.engine.setProperty('volume', 0.95)
        
        # Intentar ajustes adicionales para Windows SAPI5
        if platform.system() == "Windows":
            try:
                # Algunos drivers permiten ajustes adicionales
                # Esto depende del driver de voz instalado
                pass
            except:
                pass
    
    def speak(self, text, async_mode=False):
        """Reproduce texto como voz"""
        # Si usa motor avanzado, delegar
        if hasattr(self, 'use_advanced') and self.use_advanced:
            self.advanced_engine.speak(text, async_mode=async_mode)
            return
        
        if async_mode:
            # Ejecutar en hilo separado para no bloquear
            thread = threading.Thread(target=self._speak_sync, args=(text,))
            thread.daemon = True
            thread.start()
        else:
            self._speak_sync(text)
    
    def _speak_sync(self, text):
        """Reproduce texto de forma síncrona"""
        if self.engine is None:
            print("TTS no está inicializado")
            return
            
        try:
            if not text or len(text.strip()) == 0:
                return
            
            # Marcar que está hablando
            self._is_speaking = True
            
            # Limpiar cualquier texto anterior en la cola
            try:
                self.engine.stop()
            except:
                pass
            
            # Agregar texto a la cola
            self.engine.say(text)
            
            # Reproducir y esperar a que termine
            self.engine.runAndWait()
            
            # Marcar que terminó
            self._is_speaking = False
            
        except Exception as e:
            print(f"Error en TTS: {e}")
            self._is_speaking = False
            import traceback
            traceback.print_exc()
    
    def stop(self):
        """Detiene la reproducción"""
        try:
            if hasattr(self, 'use_advanced') and self.use_advanced:
                self.advanced_engine.stop()
            else:
                self.engine.stop()
        except:
            pass
    
    def list_voices(self):
        """Lista todas las voces disponibles"""
        if hasattr(self, 'use_advanced') and self.use_advanced:
            return self.advanced_engine.list_voices()
        elif self.engine:
            voices = self.engine.getProperty('voices')
            print("\nVoces disponibles:")
            for i, voice in enumerate(voices):
                is_neural = 'neural' in voice.name.lower()
                is_spanish = any(kw in voice.name.lower() for kw in [
                    'spanish', 'español', 'españa', 'mexico'
                ])
                markers = []
                if is_neural:
                    markers.append("NEURAL")
                if is_spanish:
                    markers.append("ESPAÑOL")
                marker_str = " [" + ", ".join(markers) + "]" if markers else ""
                print(f"  {i+1}. {voice.name}{marker_str}")
            return voices
        return []

