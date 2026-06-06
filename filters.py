"""
ЧАСТЬ 2: Цветовые фильтры
Обработка изображений с попиксельным обходом:
- Оттенки серого (Grayscale)
- Инверсия цветов
- Сепия
Все фильтры реализованы ВРУЧНУЮ через цикл for
"""

from PIL import Image
from pathlib import Path


class ImageFilters:
    def __init__(self, output_dir="output/filtered"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def grayscale(self, image_path, save_name="filtered_grayscale.png"):
        """
        Преобразование в оттенки серого
        
        ТЕОРИЯ:
        Человеческий глаз чувствителен к разным цветам по-разному.
        Глаз более чувствителен к зеленому (59%), потом к красному (30%), потом к синему (11%)
        
        Формула: Gray = 0.299*R + 0.587*G + 0.114*B
        
        Это называется "Luminosity" метод и дает наиболее реалистичный результат
        """
        print(f"⚪ Применяю фильтр Grayscale...")
        
        # Загружаем изображение
        img = Image.open(image_path).convert('RGB')
        width, height = img.size
        pixels = img.load()
        
        # Создаем новое изображение для результата
        result = Image.new('RGB', (width, height))
        result_pixels = result.load()
        
        # ПОПИКСЕЛЬНЫЙ ОБХОД
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Применяем формулу яркости
                gray = int(0.299 * r + 0.587 * g + 0.114 * b)
                
                # Все каналы одинаковые = серый цвет
                result_pixels[x, y] = (gray, gray, gray)
        
        # Сохраняем результат
        output_path = self.output_dir / save_name
        result.save(output_path, "PNG")
        
        print(f"✅ Grayscale фильтр применен: {output_path}")
        return output_path
    
    def invert(self, image_path, save_name="filtered_inverted.png"):
        """
        Инверсия цветов (негатив)
        
        ТЕОРИЯ:
        Инверсия - это вычитание каждого значения RGB из максимума (255)
        
        Формула:
        R_новый = 255 - R
        G_новый = 255 - G
        B_новый = 255 - B
        
        Белый (255,255,255) становится черным (0,0,0)
        Красный (255,0,0) становится голубым (0,255,255)
        """
        print(f"🔄 Применяю фильтр Invert...")
        
        img = Image.open(image_path).convert('RGB')
        width, height = img.size
        pixels = img.load()
        
        result = Image.new('RGB', (width, height))
        result_pixels = result.load()
        
        # ПОПИКСЕЛЬНЫЙ ОБХОД
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Инвертируем каждый канал
                r_inv = 255 - r
                g_inv = 255 - g
                b_inv = 255 - b
                
                result_pixels[x, y] = (r_inv, g_inv, b_inv)
        
        output_path = self.output_dir / save_name
        result.save(output_path, "PNG")
        
        print(f"✅ Invert фильтр применен: {output_path}")
        return output_path
    
    def sepia(self, image_path, intensity=1.0, save_name="filtered_sepia.png"):
        """
        Сепия - винтажный коричневый эффект
        
        ТЕОРИЯ:
        Сепия - это исторический способ обработки фотографий, который дает им
        теплый, коричневатый оттенок, как старые фотографии.
        
        Алгоритм:
        1. Вычисляем яркость пикселя
        2. Применяем коричневую цветовую палитру к этой яркости
        
        Формулы (для каждого пикселя RGB):
        Gray = 0.299*R + 0.587*G + 0.114*B
        
        Затем применяем коричневый оттенок:
        R_sepia = Gray * 0.393 + Gray * 0.769 * 0.5  (красный канал усиливаем)
        G_sepia = Gray * 0.349 + Gray * 0.686 * 0.5  (зеленый средний)
        B_sepia = Gray * 0.272                       (синий минимальный - дает коричневость)
        
        Но более простая и популярная формула:
        R_sepia = min(255, Gray + 110)
        G_sepia = min(255, Gray + 65)
        B_sepia = min(255, Gray + 20)
        
        Это дает теплый коричневый тон
        
        intensity параметр позволяет контролировать силу эффекта
        """
        print(f"🟤 Применяю фильтр Sepia (intensity={intensity})...")
        
        img = Image.open(image_path).convert('RGB')
        width, height = img.size
        pixels = img.load()
        
        result = Image.new('RGB', (width, height))
        result_pixels = result.load()
        
        # ПОПИКСЕЛЬНЫЙ ОБХОД
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Вычисляем яркость
                gray = int(0.299 * r + 0.587 * g + 0.114 * b)
                
                # Применяем сепия-палитру
                # Красный канал - максимум, дает тепло
                r_sepia = int(gray + 110 * intensity)
                r_sepia = min(255, r_sepia)  # Ограничиваем до 255
                
                # Зеленый канал - средний
                g_sepia = int(gray + 65 * intensity)
                g_sepia = min(255, g_sepia)
                
                # Синий канал - минимум, создает коричневость
                b_sepia = int(gray + 20 * intensity)
                b_sepia = min(255, b_sepia)
                
                result_pixels[x, y] = (r_sepia, g_sepia, b_sepia)
        
        output_path = self.output_dir / save_name
        result.save(output_path, "PNG")
        
        print(f"✅ Sepia фильтр применен: {output_path}")
        return output_path
    
    def cooler_tone(self, image_path, intensity=1.0, save_name="filtered_cool.png"):
        """
        Холодный тон (синий оттенок)
        
        Противоположность сепии - усиливаем синий канал
        """
        print(f"❄️  Применяю фильтр Cool Tone...")
        
        img = Image.open(image_path).convert('RGB')
        width, height = img.size
        pixels = img.load()
        
        result = Image.new('RGB', (width, height))
        result_pixels = result.load()
        
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Уменьшаем красный, увеличиваем синий
                r_cool = max(0, int(r * (1 - 0.2 * intensity)))
                g_cool = int(g * (1 - 0.1 * intensity))
                b_cool = min(255, int(b * (1 + 0.3 * intensity)))
                
                result_pixels[x, y] = (r_cool, g_cool, b_cool)
        
        output_path = self.output_dir / save_name
        result.save(output_path, "PNG")
        
        print(f"✅ Cool Tone фильтр применен: {output_path}")
        return output_path
    
    def warm_tone(self, image_path, intensity=1.0, save_name="filtered_warm.png"):
        """
        Теплый тон (оранжевый/желтый оттенок)
        
        Усиливаем красный и зеленый каналы, уменьшаем синий
        """
        print(f"🔥 Применяю фильтр Warm Tone...")
        
        img = Image.open(image_path).convert('RGB')
        width, height = img.size
        pixels = img.load()
        
        result = Image.new('RGB', (width, height))
        result_pixels = result.load()
        
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Увеличиваем красный и зеленый, уменьшаем синий
                r_warm = min(255, int(r * (1 + 0.2 * intensity)))
                g_warm = min(255, int(g * (1 + 0.1 * intensity)))
                b_warm = max(0, int(b * (1 - 0.3 * intensity)))
                
                result_pixels[x, y] = (r_warm, g_warm, b_warm)
        
        output_path = self.output_dir / save_name
        result.save(output_path, "PNG")
        
        print(f"✅ Warm Tone фильтр применен: {output_path}")
        return output_path
    
    def posterize(self, image_path, levels=4, save_name="filtered_posterize.png"):
        """
        Постеризация - уменьшение количества цветов
        
        Алгоритм:
        1. Для каждого цветового канала (0-255) квантуем в levels уровней
        2. Это создает "плакатный" эффект с резкими переходами цвета
        """
        print(f"🎨 Применяю фильтр Posterize (levels={levels})...")
        
        img = Image.open(image_path).convert('RGB')
        width, height = img.size
        pixels = img.load()
        
        result = Image.new('RGB', (width, height))
        result_pixels = result.load()
        
        # Вычисляем размер шага
        step = 256 // levels
        
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Квантуем каждый канал
                r_post = (r // step) * step
                g_post = (g // step) * step
                b_post = (b // step) * step
                
                result_pixels[x, y] = (r_post, g_post, b_post)
        
        output_path = self.output_dir / save_name
        result.save(output_path, "PNG")
        
        print(f"✅ Posterize фильтр применен: {output_path}")
        return output_path


def demo_filters():
    """Демонстрация работы фильтров"""
    print("\n" + "="*50)
    print("ЧАСТЬ 2: ЦВЕТОВЫЕ ФИЛЬТРЫ")
    print("="*50)
    
    # Создаем тестовое изображение
    test_img = Image.new('RGB', (400, 300))
    pixels = test_img.load()
    
    # Рисуем градиент цветов для демонстрации
    for x in range(400):
        for y in range(300):
            if y < 100:
                # Красная область
                pixels[x, y] = (255, int(x * 255 / 400), 0)
            elif y < 200:
                # Зеленая область
                pixels[x, y] = (0, 255, int(y * 255 / 300))
            else:
                # Синяя область
                pixels[x, y] = (int(x * 255 / 400), int(x * 255 / 400), 255)
    
    test_path = "test_filter_base.png"
    test_img.save(test_path)
    
    filters = ImageFilters()
    
    print("\n⚪ Grayscale (Оттенки серого):")
    filters.grayscale(test_path, "01_grayscale.png")
    
    print("\n🔄 Invert (Инверсия):")
    filters.invert(test_path, "02_inverted.png")
    
    print("\n🟤 Sepia (Винтаж):")
    filters.sepia(test_path, intensity=1.0, save_name="03_sepia.png")
    
    print("\n❄️  Cool Tone (Холодный тон):")
    filters.cooler_tone(test_path, intensity=1.0, save_name="04_cool_tone.png")
    
    print("\n🔥 Warm Tone (Теплый тон):")
    filters.warm_tone(test_path, intensity=1.0, save_name="05_warm_tone.png")
    
    print("\n🎨 Posterize (Плакат):")
    filters.posterize(test_path, levels=4, save_name="06_posterize.png")
    
    # Очищаем тестовый файл
    import os
    if os.path.exists(test_path):
        os.remove(test_path)


if __name__ == "__main__":
    demo_filters()