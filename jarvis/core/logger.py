"""
Sistema de logging para Jarvis
"""
import logging
import os
from logging.handlers import RotatingFileHandler
from datetime import datetime

class JarvisLogger:
    """Sistema de logging centralizado para Jarvis"""
    
    def __init__(self, log_dir="logs", log_level=logging.INFO, verbose=False):
        """
        Inicializa el sistema de logging
        
        Args:
            log_dir: Directorio donde guardar los logs
            log_level: Nivel de logging (DEBUG, INFO, WARNING, ERROR)
            verbose: Si es True, muestra más información en consola
        """
        self.log_dir = log_dir
        self.verbose = verbose
        
        # Crear directorio de logs si no existe
        os.makedirs(log_dir, exist_ok=True)
        
        # Configurar logger principal
        self.logger = logging.getLogger("Jarvis")
        self.logger.setLevel(log_level)
        
        # Evitar duplicados
        if not self.logger.handlers:
            # Formato de logs
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                datefmt='%Y-%m-%d %H:%M:%S'
            )
            
            # Handler para archivo (con rotación)
            log_file = os.path.join(log_dir, f"jarvis_{datetime.now().strftime('%Y%m%d')}.log")
            file_handler = RotatingFileHandler(
                log_file,
                maxBytes=10*1024*1024,  # 10MB
                backupCount=5
            )
            file_handler.setLevel(logging.DEBUG)
            file_handler.setFormatter(formatter)
            self.logger.addHandler(file_handler)
            
            # Handler para consola
            console_handler = logging.StreamHandler()
            if verbose:
                console_handler.setLevel(logging.DEBUG)
            else:
                console_handler.setLevel(logging.INFO)
            console_handler.setFormatter(formatter)
            self.logger.addHandler(console_handler)
    
    def debug(self, message):
        """Log de nivel DEBUG"""
        self.logger.debug(message)
    
    def info(self, message):
        """Log de nivel INFO"""
        self.logger.info(message)
    
    def warning(self, message):
        """Log de nivel WARNING"""
        self.logger.warning(message)
    
    def error(self, message, exc_info=False):
        """Log de nivel ERROR"""
        self.logger.error(message, exc_info=exc_info)
    
    def critical(self, message, exc_info=False):
        """Log de nivel CRITICAL"""
        self.logger.critical(message, exc_info=exc_info)

# Instancia global del logger (se inicializará en jarvis.py)
_logger_instance = None

def get_logger():
    """Obtiene la instancia global del logger"""
    global _logger_instance
    if _logger_instance is None:
        _logger_instance = JarvisLogger()
    return _logger_instance

def init_logger(log_dir="logs", log_level=logging.INFO, verbose=False):
    """Inicializa el logger global"""
    global _logger_instance
    _logger_instance = JarvisLogger(log_dir, log_level, verbose)
    return _logger_instance

