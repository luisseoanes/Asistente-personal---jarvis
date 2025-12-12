"""
Módulo para manejar consultas con LLaMA usando Ollama
"""
import requests
import json

class LLMHandler:
    def __init__(self, model="llama3.2:1b", ollama_url="http://localhost:11434"):
        self.model = model
        self.ollama_url = ollama_url
        self.conversation_history = []
    
    def check_ollama_available(self):
        """Verifica si Ollama está disponible"""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False
    
    def ensure_model_installed(self):
        """Verifica y descarga el modelo si no está instalado"""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags")
            models = response.json().get("models", [])
            model_names = [m.get("name", "") for m in models]
            
            if self.model not in model_names:
                print(f"Modelo {self.model} no encontrado. Descargando...")
                print("Esto puede tardar varios minutos. Por favor espera...")
                response = requests.post(
                    f"{self.ollama_url}/api/pull",
                    json={"name": self.model},
                    stream=True
                )
                for line in response.iter_lines():
                    if line:
                        data = json.loads(line)
                        if "status" in data:
                            print(data["status"])
                print(f"Modelo {self.model} descargado exitosamente!")
            else:
                print(f"Modelo {self.model} ya está instalado.")
        except Exception as e:
            print(f"Error al verificar/descargar modelo: {e}")
    
    def query(self, prompt, system_prompt=None):
        """Envía una consulta al modelo LLaMA"""
        if not self.check_ollama_available():
            return "Lo siento, Ollama no está disponible. Por favor, asegúrate de que Ollama esté ejecutándose."
        
        # Construir el prompt completo
        if system_prompt:
            full_prompt = f"{system_prompt}\n\nUsuario: {prompt}\nAsistente:"
        else:
            full_prompt = prompt
        
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": full_prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "top_p": 0.9,
                        "num_predict": 100,  # OPTIMIZACIÓN: Limitar tokens para respuestas más rápidas
                    }
                },
                timeout=20  # OPTIMIZACIÓN: Timeout reducido
            )
            
            if response.status_code == 200:
                result = response.json()
                answer = result.get("response", "").strip()
                
                # Guardar en historial
                self.conversation_history.append({
                    "user": prompt,
                    "assistant": answer
                })
                
                # Mantener solo las últimas 5 conversaciones
                if len(self.conversation_history) > 5:
                    self.conversation_history.pop(0)
                
                return answer
            else:
                return f"Error al comunicarse con Ollama: {response.status_code}"
                
        except requests.exceptions.Timeout:
            return "La consulta tardó demasiado. Por favor, intenta de nuevo."
        except Exception as e:
            return f"Error al procesar consulta: {str(e)}"
    
    def is_command(self, text):
        """
        Determina si el texto es un comando o una pregunta conversacional
        Usa keywords simples para velocidad, pero puede mejorarse con LLM
        """
        command_keywords = [
            "abre", "abrir", "pon", "poner", "reproduce", "ejecuta", 
            "inicia", "cierra", "cerrar", "detén", "detener",
            "sube", "baja", "volumen", "silencia", "silenciar", "activa",
            "busca", "búscame", "buscar", "búsca", "encuentra", "muéstrame",
            "abre el", "abre la", "abre los", "abre las"
        ]
        text_lower = text.lower()
        return any(keyword in text_lower for keyword in command_keywords)
    
    def detect_command_type(self, text):
        """
        Detecta el tipo de comando usando LLM para mejor precisión
        OPTIMIZACIÓN: Timeout más corto y prompt más conciso
        Retorna: 'action', 'question', o 'unknown'
        """
        if not self.check_ollama_available():
            # Fallback a método simple
            return 'action' if self.is_command(text) else 'question'
        
        # OPTIMIZACIÓN: Prompt más corto y directo para respuesta más rápida
        prompt = f"""¿Es "{text}" un COMANDO (abre, busca, pon) o PREGUNTA (qué, cómo, cuéntame)?

Responde solo: action o question"""
        
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.2,  # Más determinístico para respuesta rápida
                        "top_p": 0.8,
                        "num_predict": 5,  # Solo necesita 1 palabra, limitar tokens
                    }
                },
                timeout=5  # OPTIMIZACIÓN: Timeout más corto
            )
            
            if response.status_code == 200:
                result = response.json()
                answer = result.get("response", "").strip().lower()
                if "action" in answer:
                    return "action"
                elif "question" in answer:
                    return "question"
        except:
            pass
        
        # Fallback
        return 'action' if self.is_command(text) else 'question'

