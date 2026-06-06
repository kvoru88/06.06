"""
ЧАСТЬ 1: Генератор процедурных текстур
Создание изображений полностью программным путем:
- Шахматная доска
- Градиент
- Клетчатая сетка
- Звёздное небо
- Киберпанк-сетка
- Procedural dungeon map
"""

from PIL import Image, ImageDraw
import random
import math
from pathlib import Path


class TextureGenerator:
    def __init__(self, output_dir="output/textures"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def checkerboard(self, width=800, height=600, square_size=40, 
                    color1=(255, 255, 255), color2=(0, 0, 0), 
                    save_name="checkerboard.png"):
        """
        Создает шахматную доску
        
        Алгоритм:
        1. Проходим по всем пиксельям изображения
        2. Определяем какого они должны быть цвета на основе координат
        3. Чередуем цвета через каждые square_size пиксели
        """
        print(f"🎨 Генерирую шахматную доску ({width}x{height})...")
        
        img = Image.new('RGB', (width, height))
        pixels = img.load()
        
        for x in range(width):
            for y in range(height):
                # Определяем в каком "квадрате" находимся
                square_x = x // square_size
                square_y = y // square_size
                
                # Если сумма координат четная - первый цвет, нечетная - второй
                if (square_x + square_y) % 2 == 0:
                    pixels[x, y] = color1
                else:
                    pixels[x, y] = color2
        
        output_path = self.output_dir / save_name
        img.save(output_path, "PNG")
        print(f"✅ Шахматная доска создана: {output_path}")
        return output_path
    
    def gradient(self, width=800, height=600, 
                color_start=(255, 0, 0), color_end=(0, 0, 255),
                direction="horizontal", save_name="gradient.png"):
        """
        Создает градиент (плавный переход между цветами)
        
        Алгоритм:
        1. Для каждого пикселя вычисляем его позицию (0.0 до 1.0)
        2. Интерполируем между цветом начала и конца
        3. Применяем эффект к каждому каналу (R, G, B)
        """
        print(f"🌈 Генерирую градиент ({width}x{height})...")
        
        img = Image.new('RGB', (width, height))
        pixels = img.load()
        
        r1, g1, b1 = color_start
        r2, g2, b2 = color_end
        
        for x in range(width):
            for y in range(height):
                # Вычисляем позицию (0.0 до 1.0)
                if direction == "horizontal":
                    t = x / width
                elif direction == "vertical":
                    t = y / height
                elif direction == "diagonal":
                    t = (x + y) / (width + height)
                
                # Линейная интерполяция цвета
                r = int(r1 * (1 - t) + r2 * t)
                g = int(g1 * (1 - t) + g2 * t)
                b = int(b1 * (1 - t) + b2 * t)
                
                pixels[x, y] = (r, g, b)
        
        output_path = self.output_dir / save_name
        img.save(output_path, "PNG")
        print(f"✅ Градиент создан: {output_path}")
        return output_path
    
    def grid(self, width=800, height=600, grid_size=50,
            background=(255, 255, 255), line_color=(0, 0, 0),
            line_width=2, save_name="grid.png"):
        """
        Создает клетчатую сетку
        
        Алгоритм:
        1. Заполняем весь образ фоновым цветом
        2. Рисуем вертикальные и горизонтальные линии через каждые grid_size пиксели
        """
        print(f"📐 Генерирую сетку ({width}x{height})...")
        
        img = Image.new('RGB', (width, height), background)
        draw = ImageDraw.Draw(img)
        
        # Рисуем вертикальные линии
        for x in range(0, width, grid_size):
            draw.line([(x, 0), (x, height)], fill=line_color, width=line_width)
        
        # Рисуем горизонтальные линии
        for y in range(0, height, grid_size):
            draw.line([(0, y), (width, y)], fill=line_color, width=line_width)
        
        output_path = self.output_dir / save_name
        img.save(output_path, "PNG")
        print(f"✅ Сетка создана: {output_path}")
        return output_path
    
    def starfield(self, width=800, height=600, star_count=500,
                 save_name="starfield.png"):
        """
        Создает звёздное небо
        
        Алгоритм:
        1. Начинаем с черного фона
        2. Случайно расставляем звезды по координатам
        3. Каждой звезде присваиваем случайную яркость
        """
        print(f"⭐ Генерирую звёздное небо ({width}x{height})...")
        
        img = Image.new('RGB', (width, height), (0, 0, 0))  # Черный фон
        pixels = img.load()
        
        # Случайно расставляем звезды
        for _ in range(star_count):
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            
            # Случайная яркость звезды (палитра от темного белого до яркого)
            brightness = random.randint(150, 255)
            
            # Рисуем звезду (несколько пикселей вокруг точки)
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < width and 0 <= ny < height:
                        # Края звезды темнее центра
                        if dx == 0 and dy == 0:
                            pixels[nx, ny] = (brightness, brightness, brightness)
                        else:
                            dim = brightness // 2
                            pixels[nx, ny] = (dim, dim, dim)
        
        output_path = self.output_dir / save_name
        img.save(output_path, "PNG")
        print(f"✅ Звёздное небо создано: {output_path}")
        return output_path
    
    def cyberpunk_grid(self, width=800, height=600,
                      save_name="cyberpunk.png"):
        """
        Создает киберпанк-сетку (неоновые линии в перспективе)
        
        Алгоритм:
        1. Рисуем линии, которые идут в перспективу (сходятся в центре)
        2. Постепенно меняем цвет от пурпурного к голубому
        3. Толщина линий уменьшается с расстоянием
        """
        print(f"🤖 Генерирую киберпанк-сетку ({width}x{height})...")
        
        img = Image.new('RGB', (width, height), (0, 0, 20))  # Почти черный фон
        draw = ImageDraw.Draw(img)
        
        center_x, center_y = width // 2, height // 2
        
        # Горизонтальные линии
        for y in range(0, height, 30):
            # Цвет варьируется в зависимости от позиции
            hue_ratio = y / height
            r = int(255 * hue_ratio)  # От 0 до 255 - пурпурный к белому
            g = int(100 * (1 - abs(hue_ratio - 0.5) * 2))  # Палак в середине
            b = int(255 * (1 - hue_ratio))  # От 255 до 0 - голубой к черному
            
            # Линия с эффектом перспективы
            x_start = center_x - width // 3 * (1 - y / height)
            x_end = center_x + width // 3 * (1 - y / height)
            
            draw.line([(x_start, y), (x_end, y)], fill=(r, g, b), width=2)
        
        # Вертикальные линии
        for x in range(0, width, 30):
            hue_ratio = x / width
            r = int(255 * hue_ratio)
            g = int(100)
            b = int(255 * (1 - hue_ratio))
            
            # Линия с эффектом перспективы
            y_start = center_y - height // 3 * (1 - x / width)
            y_end = center_y + height // 3 * (1 - x / width)
            
            draw.line([(x, y_start), (x, y_end)], fill=(r, g, b), width=2)
        
        # Центральная точка
        draw.ellipse([center_x-5, center_y-5, center_x+5, center_y+5], 
                     fill=(255, 0, 255))
        
        output_path = self.output_dir / save_name
        img.save(output_path, "PNG")
        print(f"✅ Киберпанк-сетка создана: {output_path}")
        return output_path
    
    def dungeon_map(self, width=800, height=600, room_count=10,
                   save_name="dungeon.png"):
        """
        Генерирует процедурную карту подземелья
        
        Алгоритм (простой):
        1. Начинаем с черного фона (стены)
        2. Случайно генерируем комнаты (белые прямоугольники)
        3. Соединяем комнаты коридорами
        4. Добавляем врагов и сокровищ (разные цвета)
        """
        print(f"🏴‍☠️  Генерирую карту подземелья ({width}x{height})...")
        
        img = Image.new('RGB', (width, height), (20, 20, 20))  # Темные стены
        draw = ImageDraw.Draw(img)
        
        # Генерируем случайные комнаты
        rooms = []
        for _ in range(room_count):
            room_width = random.randint(80, 150)
            room_height = random.randint(80, 150)
            x = random.randint(10, width - room_width - 10)
            y = random.randint(10, height - room_height - 10)
            
            rooms.append((x, y, room_width, room_height))
            
            # Рисуем комнату (светлые полы)
            draw.rectangle([x, y, x + room_width, y + room_height],
                          fill=(200, 180, 140))  # Цвет камня
        
        # Соединяем комнаты коридорами
        for i in range(len(rooms) - 1):
            x1, y1, w1, h1 = rooms[i]
            x2, y2, w2, h2 = rooms[i + 1]
            
            center1_x = x1 + w1 // 2
            center1_y = y1 + h1 // 2
            center2_x = x2 + w2 // 2
            center2_y = y2 + h2 // 2
            
            # Горизонтальный коридор
            y_corridor = center1_y
            draw.rectangle([min(center1_x, center2_x), y_corridor - 10,
                           max(center1_x, center2_x), y_corridor + 10],
                          fill=(200, 180, 140))
            
            # Вертикальный коридор
            x_corridor = center2_x
            draw.rectangle([x_corridor - 10, min(center1_y, center2_y),
                           x_corridor + 10, max(center1_y, center2_y)],
                          fill=(200, 180, 140))
        
        # Добавляем врагов (красные точки)
        for _ in range(room_count * 2):
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            draw.ellipse([x-3, y-3, x+3, y+3], fill=(255, 0, 0))
        
        # Добавляем сокровища (золотые точки)
        for _ in range(room_count // 2):
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            draw.ellipse([x-3, y-3, x+3, y+3], fill=(255, 215, 0))
        
        output_path = self.output_dir / save_name
        img.save(output_path, "PNG")
        print(f"✅ Карта подземелья создана: {output_path}")
        return output_path


def demo_textures():
    """Демонстрация работы генератора текстур"""
    print("\n" + "="*50)
    print("ЧАСТЬ 1: ПРОЦЕДУРНЫЕ ТЕКСТУРЫ")
    print("="*50)
    
    generator = TextureGenerator()
    
    # Шахматная доска
    generator.checkerboard(
        width=800, height=600, square_size=50,
        save_name="01_checkerboard.png"
    )
    
    # Градиент горизонтальный
    generator.gradient(
        width=800, height=600,
        color_start=(255, 0, 0),
        color_end=(0, 0, 255),
        direction="horizontal",
        save_name="02_gradient_h.png"
    )
    
    # Градиент вертикальный
    generator.gradient(
        width=800, height=600,
        color_start=(0, 255, 0),
        color_end=(255, 255, 0),
        direction="vertical",
        save_name="03_gradient_v.png"
    )
    
    # Сетка
    generator.grid(
        width=800, height=600,
        grid_size=50,
        save_name="04_grid.png"
    )
    
    # Звёздное небо
    generator.starfield(
        width=800, height=600,
        star_count=300,
        save_name="05_starfield.png"
    )
    
    # Киберпанк-сетка
    generator.cyberpunk_grid(
        width=800, height=600,
        save_name="06_cyberpunk.png"
    )
    
    # Карта подземелья
    generator.dungeon_map(
        width=800, height=600,
        room_count=8,
        save_name="07_dungeon.png"
    )


if __name__ == "__main__":
    demo_textures()