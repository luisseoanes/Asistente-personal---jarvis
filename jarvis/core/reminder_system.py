"""
Sistema de recordatorios y alarmas
"""
import json
import os
import threading
import time
from datetime import datetime, timedelta
import re

class ReminderSystem:
    """Sistema de recordatorios y alarmas"""
    
    def __init__(self, reminders_file="cache/reminders.json"):
        self.reminders_file = reminders_file
        self.reminders = self._load_reminders()
        self.active_timers = {}
        self.callback = None  # Callback para notificar
        
        # Iniciar thread de verificación
        self.running = True
        self.check_thread = threading.Thread(target=self._check_reminders_loop, daemon=True)
        self.check_thread.start()
    
    def _load_reminders(self):
        """Carga recordatorios desde archivo"""
        try:
            os.makedirs(os.path.dirname(self.reminders_file), exist_ok=True)
            if os.path.exists(self.reminders_file):
                with open(self.reminders_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            pass
        return {"reminders": [], "alarms": []}
    
    def _save_reminders(self):
        """Guarda recordatorios en archivo"""
        try:
            os.makedirs(os.path.dirname(self.reminders_file), exist_ok=True)
            with open(self.reminders_file, 'w', encoding='utf-8') as f:
                json.dump(self.reminders, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"[ERROR] Error guardando recordatorios: {e}")
    
    def set_callback(self, callback_func):
        """Establece función callback para notificaciones"""
        self.callback = callback_func
    
    def add_reminder(self, text, time_str=None, minutes=None):
        """
        Agrega un recordatorio
        
        Args:
            text: Texto del recordatorio
            time_str: Hora en formato "HH:MM" o "3pm"
            minutes: Minutos desde ahora (alternativa a time_str)
        
        Returns:
            str: Mensaje de confirmación
        """
        try:
            now = datetime.now()
            
            if minutes:
                # Recordatorio en X minutos
                reminder_time = now + timedelta(minutes=minutes)
                reminder_type = "timer"
            elif time_str:
                # Parsear hora
                reminder_time = self._parse_time(time_str, now)
                if reminder_time is None:
                    return f"No pude entender la hora '{time_str}'. Usa formato '3pm' o '15:30'"
                reminder_type = "reminder"
            else:
                return "Especifica cuándo recordar. Ejemplo: 'recuérdame en 30 minutos' o 'recuérdame a las 3pm'"
            
            reminder = {
                "id": len(self.reminders["reminders"]) + len(self.reminders["alarms"]),
                "text": text,
                "time": reminder_time.isoformat(),
                "created": now.isoformat(),
                "type": reminder_type,
                "completed": False
            }
            
            if reminder_type == "timer":
                self.reminders["alarms"].append(reminder)
            else:
                self.reminders["reminders"].append(reminder)
            
            self._save_reminders()
            
            # Crear timer
            delay = (reminder_time - now).total_seconds()
            if delay > 0:
                timer = threading.Timer(delay, self._trigger_reminder, args=(reminder["id"],))
                timer.start()
                self.active_timers[reminder["id"]] = timer
            
            time_str_display = reminder_time.strftime("%H:%M")
            return f"Recordatorio configurado para las {time_str_display}: {text}"
            
        except Exception as e:
            return f"Error al crear recordatorio: {str(e)}"
    
    def _parse_time(self, time_str, reference_time):
        """Parsea una cadena de tiempo a datetime"""
        time_str = time_str.lower().strip()
        
        # Formato "3pm", "15:30", etc.
        # Hora del día
        if "pm" in time_str or "am" in time_str:
            hour_str = re.search(r'(\d+)', time_str)
            if hour_str:
                hour = int(hour_str.group(1))
                if "pm" in time_str and hour != 12:
                    hour += 12
                elif "am" in time_str and hour == 12:
                    hour = 0
                
                # Buscar minutos
                minute_match = re.search(r':(\d+)', time_str)
                minute = int(minute_match.group(1)) if minute_match else 0
                
                reminder_time = reference_time.replace(hour=hour, minute=minute, second=0, microsecond=0)
                
                # Si la hora ya pasó hoy, programar para mañana
                if reminder_time < reference_time:
                    reminder_time += timedelta(days=1)
                
                return reminder_time
        
        # Formato "15:30" o "15:30:00"
        if ":" in time_str:
            parts = time_str.split(":")
            if len(parts) >= 2:
                try:
                    hour = int(parts[0])
                    minute = int(parts[1])
                    reminder_time = reference_time.replace(hour=hour, minute=minute, second=0, microsecond=0)
                    
                    if reminder_time < reference_time:
                        reminder_time += timedelta(days=1)
                    
                    return reminder_time
                except:
                    pass
        
        return None
    
    def _trigger_reminder(self, reminder_id):
        """Ejecuta un recordatorio"""
        # Buscar recordatorio
        all_reminders = self.reminders["reminders"] + self.reminders["alarms"]
        reminder = next((r for r in all_reminders if r["id"] == reminder_id), None)
        
        if reminder and not reminder.get("completed", False):
            reminder["completed"] = True
            self._save_reminders()
            
            # Notificar
            message = f"⏰ Recordatorio: {reminder['text']}"
            if self.callback:
                self.callback(message)
            
            # Eliminar timer activo
            if reminder_id in self.active_timers:
                del self.active_timers[reminder_id]
    
    def _check_reminders_loop(self):
        """Loop que verifica recordatorios periódicamente"""
        while self.running:
            try:
                now = datetime.now()
                all_reminders = self.reminders["reminders"] + self.reminders["alarms"]
                
                for reminder in all_reminders:
                    if reminder.get("completed", False):
                        continue
                    
                    reminder_time = datetime.fromisoformat(reminder["time"])
                    if reminder_time <= now:
                        self._trigger_reminder(reminder["id"])
                
                time.sleep(10)  # Verificar cada 10 segundos
            except Exception as e:
                print(f"[ERROR] Error en check_reminders: {e}")
                time.sleep(10)
    
    def list_reminders(self):
        """Lista recordatorios pendientes"""
        all_reminders = self.reminders["reminders"] + self.reminders["alarms"]
        pending = [r for r in all_reminders if not r.get("completed", False)]
        
        if not pending:
            return "No tienes recordatorios pendientes"
        
        result = f"Recordatorios pendientes ({len(pending)}):\n"
        for reminder in sorted(pending, key=lambda x: x["time"]):
            reminder_time = datetime.fromisoformat(reminder["time"])
            time_str = reminder_time.strftime("%H:%M")
            result += f"  • {time_str}: {reminder['text']}\n"
        
        return result.strip()
    
    def clear_completed(self):
        """Limpia recordatorios completados"""
        self.reminders["reminders"] = [r for r in self.reminders["reminders"] if not r.get("completed", False)]
        self.reminders["alarms"] = [r for r in self.reminders["alarms"] if not r.get("completed", False)]
        self._save_reminders()
        return "Recordatorios completados eliminados"

