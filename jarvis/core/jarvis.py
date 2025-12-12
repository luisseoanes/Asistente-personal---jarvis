"""
Jarvis - Asistente de Voz Inteligente
Sistema principal que integra reconocimiento de voz, LLaMA y ejecución de comandos
"""
import json
import os
import sys
import logging
from jarvis.core.voice_recognition import VoiceRecognizer
from jarvis.core.tts_engine import TTSEngine
from jarvis.core.llm_handler import LLMHandler
from jarvis.core.command_executor import CommandExecutor
from jarvis.core.response_cache import ResponseCache
from jarvis.core.logger import init_logger, get_logger
from jarvis.core.response_cache import ResponseCache

class Jarvis:
    def __init__(self, config_path=None):
        """
        Inicializa Jarvis
        
        Args:
            config_path: Ruta al archivo de configuración (por defecto: config/config.json)
        """
        # Determinar ruta de configuración
        if config_path is None:
            # Buscar config.json en la carpeta config/ relativa al proyecto
            base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            config_path = os.path.join(base_dir, "config", "config.json")
        
        # Cargar configuración
        self.config = self.load_config(config_path)
        self.config_path = config_path
        
        # Inicializar logging
        log_config = self.config.get("logging", {})
        log_level = getattr(logging, log_config.get("level", "INFO").upper(), logging.INFO)
        verbose = log_config.get("verbose", False)
        log_dir = log_config.get("log_dir", "logs")
        self.logger = init_logger(log_dir, log_level, verbose)
        
        # Inicializar componentes
        # Soporte para múltiples palabras de activación
        wake_word_config = self.config.get("wake_word")
        wake_words_config = self.config.get("wake_words")
        
        # Si hay wake_words (lista), usarla; si no, usar wake_word (string o lista)
        if wake_words_config:
            wake_words = wake_words_config if isinstance(wake_words_config, list) else [wake_words_config]
        elif wake_word_config:
            # Si wake_word es una lista, usarla; si no, convertir a lista
            wake_words = wake_word_config if isinstance(wake_word_config, list) else [wake_word_config]
        else:
            wake_words = ["oye jarvis"]
        
        language = self.config.get("language", "es")
        
        self.logger.info("Inicializando Jarvis...")
        print("Inicializando Jarvis...")
        print(f"Palabras de activación: {', '.join(wake_words)}")
        self.voice_recognizer = VoiceRecognizer(wake_words=wake_words, language=f"{language}-ES")
        
        # OPTIMIZACIÓN: Configurar TTS con preferencias de voz natural
        tts_config = self.config.get("tts", {})
        engine_type = tts_config.get("engine", "auto")  # "auto", "pyttsx3", "gtts"
        voice_preference = tts_config.get("voice_preference", "natural")  # "natural" o "fast"
        
        self.tts = TTSEngine(
            language=language,
            engine_type=engine_type,
            voice_preference=voice_preference
        )
        self.llm = LLMHandler(
            model=self.config.get("llm_model", "llama3.2:1b"),
            ollama_url=self.config.get("ollama_url", "http://localhost:11434")
        )
        self.command_executor = CommandExecutor(config_file=config_path)
        
        # Configurar callback para recordatorios
        if hasattr(self.command_executor, 'reminder_system') and self.command_executor.reminder_system:
            self.command_executor.reminder_system.set_callback(self._on_reminder_triggered)
        
        # OPTIMIZACIÓN: Inicializar cache de respuestas
        self.response_cache = ResponseCache()
        
        # Verificar Ollama
        self.logger.info("Verificando Ollama...")
        print("Verificando Ollama...")
        if not self.llm.check_ollama_available():
            self.logger.warning("Ollama no está disponible")
            print("⚠️  ADVERTENCIA: Ollama no está disponible.")
            print("Por favor, instala Ollama desde https://ollama.com")
            print("Luego ejecuta: ollama pull llama3.2:1b")
            response = input("¿Deseas continuar sin Ollama? (s/n): ")
            if response.lower() != 's':
                self.logger.info("Usuario canceló sin Ollama")
                sys.exit(1)
        else:
            # Asegurar que el modelo esté instalado
            self.llm.ensure_model_installed()
            self.logger.info("Ollama verificado correctamente")
        
        # Saludo inicial
        self.tts.speak("Hola, soy Jarvis. Estoy listo para ayudarte.", async_mode=False)
        print("\n" + "="*50)
        print("Jarvis está activo. Di 'Oye Jarvis' para activarme.")
        print("Presiona Ctrl+C para salir.")
        print("="*50 + "\n")
    
    def load_config(self, config_path):
        """Carga la configuración desde JSON"""
        try:
            if os.path.exists(config_path):
                with open(config_path, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error al cargar configuración: {e}")
        return {}
    
    def process_command(self, command):
        """Procesa un comando después de la activación"""
        if not command or len(command.strip()) == 0:
            # Si no hay comando, escuchar de nuevo
            # OPTIMIZACIÓN: Timeout más corto
            self.tts.speak("¿En qué puedo ayudarte?", async_mode=False)
            command = self.voice_recognizer.listen_once(timeout=3)
            if not command:
                return
        
        self.logger.info(f"Comando recibido: {command}")
        print(f"\n📝 Comando recibido: {command}")
        
        # OPTIMIZACIÓN: Guardar en historial de aprendizaje (antes de procesar)
        command_type = None
        
        # Determinar si es un comando de acción o una pregunta conversacional
        # OPTIMIZACIÓN: Usar keywords primero (rápido), LLM solo si es ambiguo
        is_action = self.llm.is_command(command)
        
        # Si no es claramente un comando, usar LLM para casos ambiguos
        # Pero solo si el texto es corto o tiene palabras de pregunta
        if not is_action and len(command.split()) <= 5:
            # Casos ambiguos: puede ser comando o pregunta
            ambiguous_keywords = ["qué", "cuál", "cómo", "cuándo", "dónde", "por qué", "quién"]
            has_question_word = any(word in command.lower() for word in ambiguous_keywords)
            
            # Si tiene palabra de pregunta pero también podría ser comando, usar LLM
            if has_question_word and hasattr(self.llm, 'detect_command_type'):
                command_type_detected = self.llm.detect_command_type(command)
                is_action = (command_type_detected == 'action')
                command_type = command_type_detected
        
        if not command_type:
            command_type = "action" if is_action else "question"
        
        if is_action:
            # Es un comando de acción
            result = self.command_executor.execute_command(command)
            if result:
                self.logger.info(f"Comando ejecutado: {result}")
                print(f"✅ {result}")
                # Hablar el resultado del comando
                if result and len(str(result).strip()) > 0:
                    self.tts.speak(str(result), async_mode=False)
                else:
                    print("[WARN] Resultado del comando vacío, no se puede reproducir")
                # Guardar en historial (éxito)
                if self.voice_recognizer.voice_learning:
                    self.voice_recognizer.voice_learning.add_conversation(
                        command, corrected_text=None, command_type=command_type, success=True
                    )
            else:
                self.logger.warning(f"No se pudo ejecutar el comando: {command}")
                # Guardar en historial (fallo)
                if self.voice_recognizer.voice_learning:
                    self.voice_recognizer.voice_learning.add_conversation(
                        command, corrected_text=None, command_type=command_type, success=False
                    )
        else:
            # Es una pregunta conversacional - usar LLaMA
            # OPTIMIZACIÓN: Verificar cache primero
            cached_response = self.response_cache.get(command)
            if cached_response:
                self.logger.info("Respuesta desde cache")
                print(f"💬 Jarvis: {cached_response}")
                if cached_response and len(str(cached_response).strip()) > 0:
                    self.tts.speak(str(cached_response), async_mode=False)
                else:
                    print("[WARN] Respuesta del cache vacía")
            else:
                self.logger.info("Procesando pregunta con LLaMA...")
                print("🤖 Procesando con LLaMA...")
                # OPTIMIZACIÓN: Prompt más corto y directo para respuestas más rápidas
                system_prompt = """Eres Jarvis. Responde en español, máximo 2 frases. Sé conciso."""
                
                response = self.llm.query(command, system_prompt=system_prompt)
                
                # Verificar que la respuesta no esté vacía
                if not response or len(str(response).strip()) == 0:
                    response = "Lo siento, no pude generar una respuesta."
                    print("[WARN] Respuesta de LLaMA vacía, usando mensaje por defecto")
                
                # Guardar en cache
                self.response_cache.set(command, response)
                
                self.logger.info(f"Respuesta generada: {response[:50]}...")
                print(f"💬 Jarvis: {response}")
                # Hablar la respuesta (modo síncrono para asegurar que se complete)
                if response and len(str(response).strip()) > 0:
                    self.tts.speak(str(response), async_mode=False)
                else:
                    print("[ERROR] No se puede reproducir respuesta vacía")
                # Guardar en historial de aprendizaje
                if self.voice_recognizer.voice_learning:
                    self.voice_recognizer.voice_learning.add_conversation(
                        command, corrected_text=None, command_type="question", success=True
                    )
    
    def _on_reminder_triggered(self, message):
        """Callback cuando se activa un recordatorio"""
        print(f"\n⏰ {message}")
        self.logger.info(f"Recordatorio activado: {message}")
        self.tts.speak(message, async_mode=False)
    
    def run(self):
        """Inicia el bucle principal de Jarvis"""
        try:
            # Iniciar escucha continua en un hilo separado
            import threading
            listen_thread = threading.Thread(
                target=self.voice_recognizer.listen_for_wake_word,
                args=(self.process_command,),
                daemon=True
            )
            listen_thread.start()
            
            # Mantener el programa corriendo
            while True:
                import time
                time.sleep(1)
                
        except KeyboardInterrupt:
            self.logger.info("Cerrando Jarvis por interrupción del usuario")
            print("\n\n👋 Cerrando Jarvis...")
            self.voice_recognizer.stop_listening()
            self.tts.speak("Hasta luego", async_mode=False)
            sys.exit(0)
        except Exception as e:
            self.logger.error(f"Error en bucle principal: {e}", exc_info=True)
            print(f"Error: {e}")
            self.tts.speak("Ha ocurrido un error", async_mode=False)

