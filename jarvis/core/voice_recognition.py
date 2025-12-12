"""
Módulo para reconocimiento de voz y detección de palabra de activación
"""
import speech_recognition as sr
import threading
import time

class VoiceRecognizer:
    def __init__(self, wake_word="oye jarvis", language="es-ES"):
        self.wake_word = wake_word.lower()
        self.language = language
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = False
        self.is_activated = False
        
        # OPTIMIZACIÓN: Sistema de aprendizaje adaptativo (importación diferida para evitar circular)
        self.voice_learning = None
        self._init_voice_learning()
        
        # Ajustar para ruido ambiente
        print("Ajustando para ruido ambiente... Por favor, mantén silencio.")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Listo!")
        
        # Mostrar progreso de aprendizaje
        if self.voice_learning:
            progress = self.voice_learning.get_learning_progress()
            if progress > 0:
                print(f"Progreso de aprendizaje: {progress}%")
    
    def _init_voice_learning(self):
        """Inicializa el sistema de aprendizaje (importación diferida)"""
        try:
            from jarvis.core.voice_learning import VoiceLearning
            self.voice_learning = VoiceLearning()
        except Exception as e:
            print(f"Advertencia: No se pudo inicializar aprendizaje de voz: {e}")
            self.voice_learning = None
    
    def listen_for_wake_word(self, callback):
        """Escucha continuamente la palabra de activación"""
        self.is_listening = True
        print(f"Escuchando palabra de activación: '{self.wake_word}'...")
        
        while self.is_listening:
            try:
                with self.microphone as source:
                    # OPTIMIZACIÓN: Timeout más corto y límite de frase más corto para respuesta más rápida
                    audio = self.recognizer.listen(source, timeout=0.5, phrase_time_limit=2)
                
                try:
                    # Reconocer usando Google Speech Recognition (gratis)
                    raw_text = self.recognizer.recognize_google(audio, language=self.language)
                    print(f"Escuchado (raw): {raw_text}")
                    
                    # OPTIMIZACIÓN: Aplicar correcciones aprendidas
                    if self.voice_learning:
                        text = self.voice_learning.correct_text(raw_text).lower()
                        print(f"Escuchado (corregido): {text}")
                    else:
                        text = raw_text.lower()
                        print(f"Escuchado: {text}")
                    
                    # Verificar si contiene la palabra de activación (con variaciones)
                    wake_variations = [
                        self.wake_word,
                        "oí jarvis",
                        "oy jarvis",
                        "oye jarvis",
                        "oí jarvis",
                    ]
                    
                    activated = any(variation in text for variation in wake_variations)
                    
                    if activated:
                        print("¡Jarvis activado!")
                        self.is_activated = True
                        # Extraer comando después de cualquier variación de wake word
                        for variation in wake_variations:
                            if variation in text:
                                command = text.replace(variation, "").strip()
                                break
                        else:
                            command = text.replace(self.wake_word, "").strip()
                        
                        callback(command)
                        self.is_activated = False
                        
                except sr.UnknownValueError:
                    # No se entendió el audio, continuar escuchando
                    pass
                except sr.RequestError as e:
                    print(f"Error en el servicio de reconocimiento: {e}")
                    time.sleep(1)
                    
            except sr.WaitTimeoutError:
                # Timeout, continuar escuchando
                pass
            except Exception as e:
                print(f"Error en reconocimiento: {e}")
                time.sleep(1)
    
    def listen_once(self, timeout=3):
        """Escucha una vez y retorna el texto reconocido"""
        try:
            with self.microphone as source:
                print("Escuchando...")
                # OPTIMIZACIÓN: Timeout y límite más cortos para respuesta más rápida
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=5)
            
            try:
                raw_text = self.recognizer.recognize_google(audio, language=self.language)
                print(f"Comando reconocido (raw): {raw_text}")
                
                # OPTIMIZACIÓN: Aplicar correcciones aprendidas
                if self.voice_learning:
                    text = self.voice_learning.correct_text(raw_text)
                    print(f"Comando reconocido (corregido): {text}")
                else:
                    text = raw_text
                    print(f"Comando reconocido: {text}")
                return text.lower()
            except sr.UnknownValueError:
                print("No se pudo entender el audio")
                return None
            except sr.RequestError as e:
                print(f"Error en el servicio de reconocimiento: {e}")
                return None
        except sr.WaitTimeoutError:
            print("Tiempo de espera agotado")
            return None
        except Exception as e:
            print(f"Error: {e}")
            return None
    
    def stop_listening(self):
        """Detiene la escucha"""
        self.is_listening = False

