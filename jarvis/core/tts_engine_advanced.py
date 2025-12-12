"""
Motor TTS avanzado con soporte para múltiples engines y voces más naturales
"""
import threading
import queue
import platform

class AdvancedTTSEngine:
    """Motor TTS avanzado con soporte para múltiples engines"""
    
    def __init__(self, engine_type="auto", language="es", voice_preference="natural"):
        """
        Inicializa el motor TTS
        
        Args:
            engine_type: "pyttsx3", "gtts", o "auto" (elige el mejor disponible)
            language: Idioma ("es", "en", etc.)
            voice_preference: "natural" (prioriza voces naturales), "fast" (prioriza velocidad)
        """
        self.engine_type = engine_type
        self.language = language
        self.voice_preference = voice_preference
        self.engine = None
        self.engine_name = None
        self._is_speaking = False
        
        self._init_engine()
    
    def _init_engine(self):
        """Inicializa el motor TTS según la preferencia"""
        if self.engine_type == "auto":
            # Intentar gTTS primero (más natural), luego pyttsx3
            if self._try_gtts():
                return
            elif self._try_pyttsx3():
                return
            else:
                print("[ERROR] No se pudo inicializar ningún motor TTS")
        elif self.engine_type == "gtts":
            if self._try_gtts():
                # Inicializar pyttsx3 como respaldo para cuando no hay internet
                # IMPORTANTE: as_backup=True para no sobrescribir el motor principal
                self._try_pyttsx3(as_backup=True)
                print(f"[OK] Motor principal: {self.engine_name}, Respaldo: pyttsx3")
            else:
                # Si gTTS falla, intentar pyttsx3 como motor principal
                print("[WARN] gTTS no disponible, usando pyttsx3")
                self._try_pyttsx3(as_backup=False)
        elif self.engine_type == "pyttsx3":
            self._try_pyttsx3()
    
    def _try_gtts(self):
        """Intenta inicializar gTTS (Google TTS - más natural pero requiere internet)"""
        try:
            from gtts import gTTS
            import pygame
            import io
            import tempfile
            import os
            
            self.gtts = gTTS
            self.pygame = pygame
            self.io = io
            self.tempfile = tempfile
            self.os = os
            
            # Inicializar pygame mixer
            pygame.mixer.init()
            
            self.engine = "gtts"
            self.engine_name = "Google TTS (Natural)"
            print(f"[OK] Motor TTS: {self.engine_name}")
            return True
        except ImportError:
            return False
        except Exception as e:
            print(f"[WARN] gTTS no disponible: {e}")
            return False
    
    def _try_pyttsx3(self, as_backup=False):
        """Intenta inicializar pyttsx3 (offline)
        
        Args:
            as_backup: Si es True, solo inicializa como respaldo sin cambiar el motor principal
        """
        try:
            import pyttsx3
            self.engine_pyttsx3 = pyttsx3.init()
            self._setup_pyttsx3_voice()
            
            # Solo establecer como motor principal si no es respaldo
            if not as_backup:
                self.engine = "pyttsx3"
                self.engine_name = "pyttsx3 (Offline)"
                print(f"[OK] Motor TTS: {self.engine_name}")
            else:
                print(f"[OK] pyttsx3 inicializado como respaldo")
            
            return True
        except Exception as e:
            print(f"[ERROR] pyttsx3 no disponible: {e}")
            return False
    
    def _setup_pyttsx3_voice(self):
        """Configura la mejor voz disponible en pyttsx3"""
        voices = self.engine_pyttsx3.getProperty('voices')
        
        if self.language == "es":
            # Buscar voces en español
            spanish_voices = []
            neural_voices = []  # Voces neurales (más naturales)
            
            for voice in voices:
                voice_name_lower = voice.name.lower()
                
                # Verificar si es español
                is_spanish = any(kw in voice_name_lower for kw in [
                    'spanish', 'español', 'españa', 'mexico', 'méxico', 'latino'
                ])
                
                if is_spanish:
                    spanish_voices.append(voice)
                    # Buscar voces neurales (Windows 10+)
                    if any(kw in voice_name_lower for kw in ['neural', 'zira', 'helena']):
                        neural_voices.append(voice)
            
            # Priorizar voces neurales si están disponibles
            if neural_voices and self.voice_preference == "natural":
                selected_voice = neural_voices[0]
                self.engine_pyttsx3.setProperty('voice', selected_voice.id)
                print(f"Voz seleccionada (Neural): {selected_voice.name}")
            elif spanish_voices:
                # Preferir voces femeninas (generalmente suenan más naturales)
                female_voices = [v for v in spanish_voices if any(
                    kw in v.name.lower() for kw in ['zira', 'helena', 'female', 'femenina']
                )]
                if female_voices:
                    selected_voice = female_voices[0]
                else:
                    selected_voice = spanish_voices[0]
                self.engine_pyttsx3.setProperty('voice', selected_voice.id)
                print(f"Voz seleccionada: {selected_voice.name}")
            else:
                print("[WARN] No se encontró voz en español, usando predeterminada")
        
        # Configuración optimizada para sonido más natural
        # Velocidad más lenta = más natural
        self.engine_pyttsx3.setProperty('rate', 145)  # Un poco más lento
        
        # Volumen alto
        self.engine_pyttsx3.setProperty('volume', 0.95)
        
        # Intentar ajustar tono si está disponible (algunos drivers lo soportan)
        try:
            # Para Windows SAPI5, algunos drivers permiten ajustar pitch
            # Esto depende del driver de voz instalado
            pass
        except:
            pass
    
    def speak(self, text, async_mode=False):
        """Reproduce texto como voz"""
        if async_mode:
            thread = threading.Thread(target=self._speak_sync, args=(text,))
            thread.daemon = True
            thread.start()
        else:
            self._speak_sync(text)
    
    def _speak_sync(self, text):
        """Reproduce texto de forma síncrona"""
        if not self.engine:
            print("[ERROR] Motor TTS no inicializado")
            return
        
        if not text:
            print("[WARN] Texto vacío o None")
            return
        
        text_str = str(text).strip()
        if len(text_str) == 0:
            print("[WARN] Texto vacío después de strip")
            return
        
        print(f"[TTS] Motor activo: {self.engine}")
        print(f"[TTS] Iniciando reproducción: '{text_str[:100]}...'")
        
        try:
            self._is_speaking = True
            
            if self.engine == "gtts":
                self._speak_gtts(text_str)
            elif self.engine == "pyttsx3":
                self._speak_pyttsx3(text_str)
            else:
                print(f"[ERROR] Motor desconocido: {self.engine}")
            
            self._is_speaking = False
            print("[TTS] Reproducción completada")
        except Exception as e:
            print(f"[ERROR] Error en TTS: {e}")
            self._is_speaking = False
            import traceback
            traceback.print_exc()
    
    def _speak_gtts(self, text):
        """Reproduce usando gTTS (más natural)"""
        if not text or len(str(text).strip()) == 0:
            print("[WARN] Texto vacío, no se puede reproducir")
            return
        
        print(f"[TTS] Reproduciendo con gTTS: {text[:50]}...")
        
        try:
            # Verificar conexión a internet primero
            import urllib.request
            try:
                urllib.request.urlopen('https://www.google.com', timeout=3)
            except:
                print("[WARN] Sin conexión a internet detectada")
                raise ConnectionError("Sin conexión a internet")
            
            # Crear archivo temporal
            with self.tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as tmp_file:
                tmp_path = tmp_file.name
            
            print(f"[TTS] Generando audio...")
            # Generar audio con gTTS
            tts = self.gtts(text=str(text), lang='es', slow=False)
            tts.save(tmp_path)
            print(f"[TTS] Audio generado, reproduciendo...")
            
            # Asegurar que pygame mixer esté inicializado
            if not self.pygame.mixer.get_init():
                self.pygame.mixer.init()
            
            # Reproducir con pygame
            self.pygame.mixer.music.load(tmp_path)
            self.pygame.mixer.music.play()
            
            # Esperar a que termine
            timeout = 0
            max_timeout = 300  # 30 segundos máximo
            while self.pygame.mixer.music.get_busy() and timeout < max_timeout:
                self.pygame.time.Clock().tick(10)
                timeout += 1
            
            if timeout >= max_timeout:
                print("[WARN] Timeout al reproducir audio")
                self.pygame.mixer.music.stop()
            
            print(f"[TTS] Audio reproducido correctamente")
            
            # Limpiar archivo temporal
            try:
                self.os.unlink(tmp_path)
            except Exception as cleanup_error:
                print(f"[WARN] No se pudo eliminar archivo temporal: {cleanup_error}")
                
        except ConnectionError as e:
            print(f"[WARN] Sin conexión a internet. gTTS no disponible: {e}")
            # Fallback a pyttsx3
            self._fallback_to_pyttsx3(text)
        except Exception as e:
            error_msg = str(e).lower()
            print(f"[ERROR] Error en gTTS: {e}")
            import traceback
            traceback.print_exc()
            
            # Verificar si es error de conexión
            if any(keyword in error_msg for keyword in ['connection', 'network', 'internet', 'timeout', 'unreachable']):
                print("[WARN] Problema de conexión detectado")
            else:
                print(f"[WARN] Error desconocido en gTTS: {e}")
            
            # Fallback a pyttsx3
            self._fallback_to_pyttsx3(text)
    
    def _fallback_to_pyttsx3(self, text):
        """Cambia a pyttsx3 como respaldo"""
        if hasattr(self, 'engine_pyttsx3') and self.engine_pyttsx3:
            print("[INFO] Cambiando a pyttsx3 (offline)...")
            self._speak_pyttsx3(text)
        else:
            # Intentar inicializar pyttsx3 como último recurso
            try:
                import pyttsx3
                self.engine_pyttsx3 = pyttsx3.init()
                self._setup_pyttsx3_voice()
                print("[INFO] Usando pyttsx3 como respaldo...")
                self._speak_pyttsx3(text)
            except Exception as e:
                print(f"[ERROR] No se pudo usar ningún motor TTS: {e}")
                import traceback
                traceback.print_exc()
    
    def _speak_pyttsx3(self, text):
        """Reproduce usando pyttsx3 (offline)"""
        if not text or len(str(text).strip()) == 0:
            print("[WARN] Texto vacío para pyttsx3")
            return
        
        print(f"[TTS] Reproduciendo con pyttsx3: {text[:50]}...")
        try:
            self.engine_pyttsx3.stop()
            self.engine_pyttsx3.say(str(text))
            self.engine_pyttsx3.runAndWait()
            print("[TTS] pyttsx3 completado")
        except Exception as e:
            print(f"[ERROR] Error en pyttsx3: {e}")
            import traceback
            traceback.print_exc()
    
    def stop(self):
        """Detiene la reproducción"""
        try:
            if self.engine == "gtts":
                self.pygame.mixer.music.stop()
            elif self.engine == "pyttsx3":
                self.engine_pyttsx3.stop()
        except:
            pass
    
    def list_voices(self):
        """Lista todas las voces disponibles"""
        if self.engine == "pyttsx3":
            voices = self.engine_pyttsx3.getProperty('voices')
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
        else:
            print("gTTS usa voces en la nube, no hay lista local")
            return []

