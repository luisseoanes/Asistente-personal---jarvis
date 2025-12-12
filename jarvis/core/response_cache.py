"""
Cache simple para respuestas comunes y mejorar velocidad
"""
import hashlib
import json
import os
from datetime import datetime, timedelta

class ResponseCache:
    """Cache simple con expiración para respuestas"""
    
    def __init__(self, cache_file="cache/responses.json", ttl_hours=24):
        """
        Inicializa el cache
        
        Args:
            cache_file: Archivo donde guardar el cache
            ttl_hours: Tiempo de vida del cache en horas
        """
        self.cache_file = cache_file
        self.ttl = timedelta(hours=ttl_hours)
        self.cache = self._load_cache()
    
    def _load_cache(self):
        """Carga el cache desde archivo"""
        try:
            os.makedirs(os.path.dirname(self.cache_file), exist_ok=True)
            if os.path.exists(self.cache_file):
                with open(self.cache_file, 'r', encoding='utf-8') as f:
                    cache_data = json.load(f)
                    # Filtrar entradas expiradas
                    now = datetime.now()
                    valid_cache = {}
                    for key, value in cache_data.items():
                        expires = datetime.fromisoformat(value['expires'])
                        if now < expires:
                            valid_cache[key] = value
                    return valid_cache
        except:
            pass
        return {}
    
    def _save_cache(self):
        """Guarda el cache en archivo"""
        try:
            os.makedirs(os.path.dirname(self.cache_file), exist_ok=True)
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(self.cache, f, indent=2, ensure_ascii=False)
        except:
            pass
    
    def _get_key(self, text):
        """Genera una clave hash para el texto"""
        return hashlib.md5(text.lower().encode('utf-8')).hexdigest()
    
    def get(self, text):
        """Obtiene una respuesta del cache si existe y no ha expirado"""
        key = self._get_key(text)
        if key in self.cache:
            entry = self.cache[key]
            expires = datetime.fromisoformat(entry['expires'])
            if datetime.now() < expires:
                return entry['response']
            else:
                # Eliminar entrada expirada
                del self.cache[key]
        return None
    
    def set(self, text, response):
        """Guarda una respuesta en el cache"""
        key = self._get_key(text)
        expires = datetime.now() + self.ttl
        self.cache[key] = {
            'query': text,
            'response': response,
            'expires': expires.isoformat()
        }
        self._save_cache()
    
    def clear(self):
        """Limpia todo el cache"""
        self.cache = {}
        self._save_cache()

