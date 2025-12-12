"""
Sistema de aprendizaje adaptativo para mejorar reconocimiento de voz
Aprende de las conversaciones para mejorar progresivamente
"""
import json
import os
from collections import Counter, defaultdict
from datetime import datetime
import re

class VoiceLearning:
    """Sistema que aprende de las conversaciones para mejorar reconocimiento"""
    
    def __init__(self, history_file="cache/voice_history.json"):
        """
        Inicializa el sistema de aprendizaje
        
        Args:
            history_file: Archivo donde guardar el historial
        """
        self.history_file = history_file
        self.history = self._load_history()
        self.corrections = self._build_corrections_map()
        self.user_patterns = self._analyze_patterns()
    
    def _load_history(self):
        """Carga el historial de conversaciones"""
        try:
            os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
            if os.path.exists(self.history_file):
                with open(self.history_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return {
            "conversations": [],
            "corrections": {},
            "patterns": {},
            "stats": {
                "total_conversations": 0,
                "total_commands": 0,
                "total_questions": 0
            }
        }
    
    def _save_history(self):
        """Guarda el historial en archivo"""
        try:
            os.makedirs(os.path.dirname(self.history_file), exist_ok=True)
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error guardando historial: {e}")
    
    def add_conversation(self, recognized_text, corrected_text=None, command_type=None, success=True):
        """
        Agrega una conversación al historial
        
        Args:
            recognized_text: Texto reconocido por el sistema
            corrected_text: Texto corregido (si hubo corrección manual)
            command_type: Tipo de comando ('action' o 'question')
            success: Si el comando fue exitoso
        """
        conversation = {
            "timestamp": datetime.now().isoformat(),
            "recognized": recognized_text,
            "corrected": corrected_text,
            "command_type": command_type,
            "success": success
        }
        
        self.history["conversations"].append(conversation)
        
        # Mantener solo las últimas 1000 conversaciones
        if len(self.history["conversations"]) > 1000:
            self.history["conversations"] = self.history["conversations"][-1000:]
        
        # Actualizar estadísticas
        if command_type:
            if command_type == "action":
                self.history["stats"]["total_commands"] += 1
            else:
                self.history["stats"]["total_questions"] += 1
        self.history["stats"]["total_conversations"] += 1
        
        # Si hay corrección, aprender de ella
        if corrected_text and corrected_text != recognized_text:
            self._learn_correction(recognized_text, corrected_text)
        
        self._save_history()
        self.corrections = self._build_corrections_map()
        self.user_patterns = self._analyze_patterns()
    
    def _learn_correction(self, recognized, corrected):
        """Aprende de una corrección manual"""
        if "corrections" not in self.history:
            self.history["corrections"] = {}
        
        # Guardar corrección
        if recognized not in self.history["corrections"]:
            self.history["corrections"][recognized] = {}
        
        if corrected not in self.history["corrections"][recognized]:
            self.history["corrections"][recognized][corrected] = 0
        
        self.history["corrections"][recognized][corrected] += 1
    
    def _build_corrections_map(self):
        """Construye mapa de correcciones más comunes"""
        corrections_map = {}
        
        if "corrections" in self.history:
            for recognized, corrections in self.history["corrections"].items():
                # Obtener la corrección más común
                most_common = max(corrections.items(), key=lambda x: x[1])
                if most_common[1] >= 2:  # Al menos 2 ocurrencias
                    corrections_map[recognized.lower()] = most_common[0]
        
        return corrections_map
    
    def _analyze_patterns(self):
        """Analiza patrones de uso del usuario"""
        patterns = {
            "common_phrases": Counter(),
            "command_variations": defaultdict(list),
            "wake_word_variations": Counter()
        }
        
        for conv in self.history.get("conversations", [])[-500:]:  # Últimas 500
            recognized = conv.get("recognized", "").lower()
            
            # Analizar frases comunes
            words = recognized.split()
            if len(words) >= 2:
                for i in range(len(words) - 1):
                    phrase = f"{words[i]} {words[i+1]}"
                    patterns["common_phrases"][phrase] += 1
            
            # Analizar variaciones de comandos
            if conv.get("command_type") == "action":
                # Extraer verbo y objeto
                for word in ["abre", "abrir", "pon", "busca"]:
                    if word in recognized:
                        patterns["command_variations"][word].append(recognized)
        
        return patterns
    
    def correct_text(self, recognized_text):
        """
        Corrige texto reconocido basado en historial de aprendizaje
        
        Args:
            recognized_text: Texto reconocido por el sistema
        
        Returns:
            Texto corregido
        """
        if not recognized_text:
            return recognized_text
        
        text_lower = recognized_text.lower()
        corrected = recognized_text
        
        # Aplicar correcciones aprendidas
        for wrong, correct in self.corrections.items():
            if wrong in text_lower:
                corrected = corrected.replace(wrong, correct)
                # También reemplazar con capitalización correcta
                corrected = re.sub(
                    re.escape(wrong), 
                    correct, 
                    corrected, 
                    flags=re.IGNORECASE
                )
        
        # Aplicar correcciones comunes de reconocimiento de voz
        common_fixes = {
            "oye jarvis": "oye jarvis",
            "oí jarvis": "oye jarvis",
            "oy jarvis": "oye jarvis",
            "abre el": "abre",
            "abre la": "abre",
            "búscame": "búscame",
            "búsca me": "búscame",
            "busca me": "búscame",
        }
        
        for wrong, correct in common_fixes.items():
            if wrong in text_lower:
                corrected = re.sub(
                    re.escape(wrong), 
                    correct, 
                    corrected, 
                    flags=re.IGNORECASE
                )
        
        return corrected.strip()
    
    def suggest_correction(self, recognized_text, context=None):
        """
        Sugiere correcciones basadas en patrones aprendidos
        
        Args:
            recognized_text: Texto reconocido
            context: Contexto adicional (opcional)
        
        Returns:
            Lista de sugerencias de corrección
        """
        suggestions = []
        text_lower = recognized_text.lower()
        
        # Buscar frases similares en el historial
        for conv in self.history.get("conversations", [])[-100:]:
            hist_text = conv.get("corrected") or conv.get("recognized", "")
            if hist_text and hist_text != recognized_text:
                # Calcular similitud simple
                common_words = set(text_lower.split()) & set(hist_text.lower().split())
                if len(common_words) >= 2:
                    suggestions.append(hist_text)
        
        # Devolver sugerencias únicas
        return list(set(suggestings[:5]))  # Máximo 5 sugerencias
    
    def get_stats(self):
        """Obtiene estadísticas de uso"""
        return self.history.get("stats", {})
    
    def get_learning_progress(self):
        """Obtiene progreso de aprendizaje"""
        total = self.history["stats"]["total_conversations"]
        corrections_count = sum(
            sum(c.values()) for c in self.history.get("corrections", {}).values()
        )
        
        if total == 0:
            return 0
        
        # Progreso basado en número de conversaciones y correcciones
        progress = min(100, (total / 100) * 50 + (corrections_count / 10) * 50)
        return int(progress)

