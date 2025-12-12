"""
Módulo para reconocimiento de voz y detección de palabra de activación
"""
import speech_recognition as sr
import threading
import time

class VoiceRecognizer:
    def __init__(self, wake_word="oye jarvis", language="es-ES", wake_words=None):
        # Soporte para múltiples palabras de activación
        if wake_words is None:
            # Si solo se proporciona una palabra, convertir a lista
            if isinstance(wake_word, str):
                self.wake_words = [wake_word.lower()]
            else:
                self.wake_words = [w.lower() for w in wake_word] if isinstance(wake_word, list) else ["oye jarvis"]
        else:
            # Si se proporciona lista de wake_words, usarla
            if isinstance(wake_words, list):
                self.wake_words = [w.lower() for w in wake_words]
            else:
                self.wake_words = [wake_words.lower()]
        
        # Mantener compatibilidad con código antiguo
        self.wake_word = self.wake_words[0] if self.wake_words else "oye jarvis"
        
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
        wake_words_str = "', '".join(self.wake_words)
        print(f"Escuchando palabras de activación: '{wake_words_str}'...")
        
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
                    
                    # Generar todas las variaciones posibles para todas las palabras de activación
                    wake_variations = []
                    for wake_word in self.wake_words:
                        # Variaciones comunes para cada palabra de activación
                        base_word = wake_word.replace("oye ", "").replace("oí ", "").replace("oy ", "")
                        wake_variations.extend([
                            wake_word,
                            f"oí {base_word}",
                            f"oy {base_word}",
                            f"oye {base_word}",
                            f"oí {base_word}",
                        ])
                    
                    # Verificar si contiene alguna palabra de activación
                    activated = False
                    matched_wake_word = None
                    for variation in wake_variations:
                        if variation in text:
                            activated = True
                            matched_wake_word = variation
                            break
                    
                    if activated:
                        print(f"¡Jarvis activado! (palabra: '{matched_wake_word}')")
                        self.is_activated = True
                        # Extraer comando después de cualquier variación de wake word
                        command = text
                        for variation in wake_variations:
                            if variation in command:
                                command = command.replace(variation, "").strip()
                                break
                        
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

