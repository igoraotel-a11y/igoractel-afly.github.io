import os
import random
import time

class SecretSurprise:
    def __init__(self):
        self.activated = False
    
    def show_loading(self):
        """Крутая загрузка"""
        print("🎮 Запускаю секретный режим...")
        for i in range(3):
            print(f"{'🔄' * (i + 1)} Загрузка...")
            time.sleep(1)
    
    def check_system(self):
        """Проверяем систему"""
        print("\n🔍 Анализирую твою систему...")
        time.sleep(2)
        
        # Имитация проверки
        checks = [
            "✅ Проверка игровых настроек... УСПЕХ",
            "✅ Сканирование производительности... НОРМ", 
            "✅ Анализ места на диске... ОК",
            "✅ Проверка температуры... В ПРЕДЕЛАХ"
        ]
        
        for check in checks:
            print(check)
            time.sleep(0.5)
    
    def generate_tips(self):
        """Генерируем полезные советы"""
        tips = [
            "💡 Закрой лишние вкладки браузера перед игрой - получишь +10% FPS",
            "🎮 Настрой графику в играх: выключи сглаживание, включи DLSS/FSR",
            "🔧 Раз в месяц чисти систему от временных файлов", 
            "💾 Оставь 15% свободного места на системном диске",
            "🎵 Выключи ненужные фоновые приложения для лучшей производительности",
            "🚀 Обновляй драйвера видеокарты раз в 2-3 месяца"
        ]
        return random.sample(tips, 3)
    
    def show_motivation(self):
        """Мотивируем бро"""
        messages = [
            "🔥 Ты - будущий киберспортсмен!",
            "💪 С такими настройками любой ПК будет летать!",
            "🎯 Помни: крутые скилы важнее крутого железа!",
            "🚀 Ты уже настроил кастомную прошивку - это уровень PRO!",
            "⭐ Твой геймерский потенциал безграничен!"
        ]
        return random.choice(messages)
    
    def activate(self):
        """Запускаем сюрприз"""
        if self.activated:
            return
            
        print("=" * 50)
        print("🎁 ОБНАРУЖЕН СЕКРЕТНЫЙ СЮРПРИЗ!")
        print("=" * 50)
        
        self.show_loading()
        self.check_system()
        
        print("\n" + "✨" * 25)
        print("ВОТ ТВОЙ ПЕРСОНАЛЬНЫЙ ГЕЙМЕРСКИЙ БУСТ!")
        print("✨" * 25)
        
        print("\n🎯 СЕГОДНЯ СДЕЛАЙ ЭТО:")
        tips = self.generate_tips()
        for i, tip in enumerate(tips, 1):
            print(f"{i}. {tip}")
        
        print(f"\n💫 {self.show_motivation()}")
        
        # Случайный бонус
        bonuses = [
            "🎮 +15% к точности в шутерах",
            "💾 +5ГБ виртуальной оперативки", 
            "🚀 Система ускорена на 20%",
            "🔥 Автоматически применены PRO-настройки",
            "⭐ Твой игровой авторитет повышен!"
        ]
        
        print(f"\n🎉 БОНУС: {random.choice(bonuses)}")
        print("\n" + "=" * 50)
        print("Создано специально для тебя! 💝")
        print("=" * 50)
        
        self.activated = True

# Создаем и сразу запускаем сюрприз
if __name__ == "__main__":
    surprise = SecretSurprise()
    surprise.activate()