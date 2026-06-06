"""
ЧАСТЬ 1: Генератор мемов
Функции:
- Загрузка изображения и добавление текста
- Белый текст с черной обводкой
- Выравнивание по центру
- Deep fried meme эффект
- Демотиватор стиль
- Ретро стиль форумов
- Рисованные смайлики и иконки через PIL
"""

from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import random
import os
import math
from pathlib import Path


# ============================================================
#  БАНК ТЕКСТОВ
# ============================================================
MEME_TEXTS_TOP = [
    "КОГДА НАКОНЕЦ-ТО",
    "ТЫ ТАКОЙ:",
    "ОЖИДАНИЕ:",
    "ПЛАНИРОВАЛ",
    "Я В ПЯТНИЦУ ВЕЧЕРОМ",
    "УЧИТЕЛЬ НА УРОКЕ:",
    "МОЙ МОЗГ В 3 НОЧИ:",
    "КОГДА СДАЛ ЭКЗАМЕН",
    "ЕСЛИ БЫ КОШКИ МОГЛИ ГОВОРИТЬ:",
    "Я ДУМАЛ ЧТО:",
    "КОГДА УСНУЛ В 10 ВЕЧЕРА",
    "МОЙ КОД:",
    "ДЕДЛАЙН ЧЕРЕЗ ЧАС:",
    "ПРОГРАММИСТ ВИДИТ БАГ:",
    "КОГДА ИНТЕРНЕТ ПРОПАЛ:",
    "МОЯ МОТИВАЦИЯ:",
    "ВСЕ ЛЮДИ:",
    "Я С ПОНЕДЕЛЬНИКА:",
    "РАБОТА В 9 УТРА:",
    "КОФЕ КОНЧИЛСЯ:",
]

MEME_TEXTS_BOTTOM = [
    "ВСЕ РАВНО НЕ ПОЛУЧИЛОСЬ",
    "РЕАЛЬНОСТЬ:",
    "Я В РЕАЛЬНОСТИ:",
    "ЧТО СЛУЧИЛОСЬ",
    "А ВСТАЛ В СУББОТУ",
    "Я НА ЛЕКЦИИ:",
    "ХОЧУ СПАТЬ",
    "И ЗАБЫЛ ПРО ВСЕ",
    "СКАЖУТ ЧТО-ТО УЖАСНОЕ",
    "ЭТО СОВСЕМ ДРУГОЕ",
    "А ПРОСНУЛСЯ В 4 УТРА",
    "РАБОТАЕТ У ВСЕХ КРОМЕ МЕНЯ",
    "Я УЖЕ ВСЕ СДАЛ",
    "УДАЛЯЕТ И ПИШЕТ ЗАНОВО",
    "НАЧАЛ ПЛАКАТЬ",
    "ПОЯВЛЯЕТСЯ В САМЫЙ НУЖНЫЙ МОМЕНТ",
    "Я: ДА НУ И ЧТО",
    "МОЖЕТ В СЛЕДУЮЩУЮ НЕДЕЛЮ",
    "Я УВОЛЮСЬ В ОБЕД",
    "КУПИЛ ШЕСТЬ ЧАШЕК",
]

DEMOTIVATOR_TITLES = [
    "МОТИВАЦИЯ",
    "УСПЕХ",
    "ОПТИМИЗМ",
    "ТРУДОЛЮБИЕ",
    "ПЛАНИРОВАНИЕ",
    "ДИСЦИПЛИНА",
    "ОПЫТ",
    "УДАЧА",
    "НАСТОЙЧИВОСТЬ",
    "ГЕНИАЛЬНОСТЬ",
]

DEMOTIVATOR_SUBTITLES = [
    "Иногда лучше просто лечь спать",
    "Она была права, но оказалась слева",
    "Всё получится. Когда-нибудь. Может быть.",
    "Один шаг вперед, два шага назад — это танец",
    "Лучший план — никакого плана",
    "Много лет практики — ноль результата",
    "Набил шишки, стал мудрее, лег обратно",
    "Удача любит упорных. Упорных она и наказывает.",
    "Никогда не сдавайся. Но иногда можно подумать.",
    "Если долго смотреть на код — он не исправится",
]


# ============================================================
#  ИКОНКИ / СМАЙЛИКИ — рисуем PIL-инструментами
# ============================================================

def draw_smiley(draw, cx, cy, r, mood="happy", color=(255, 220, 0)):
    """Рисует смайлик: face + eyes + mouth"""
    # Лицо
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color, outline=(0,0,0), width=max(2, r//15))

    ey = cy - r//4
    ex_l = cx - r//3
    ex_r = cx + r//3
    er = max(2, r//8)

    # Глаза
    if mood == "dead":
        # Крестики
        for ex in [ex_l, ex_r]:
            draw.line([ex-er, ey-er, ex+er, ey+er], fill=(0,0,0), width=max(2,r//20))
            draw.line([ex+er, ey-er, ex-er, ey+er], fill=(0,0,0), width=max(2,r//20))
    elif mood == "cool":
        # Очки
        draw.rectangle([ex_l-er*2, ey-er, ex_l+er*2, ey+er], fill=(0,0,0))
        draw.rectangle([ex_r-er*2, ey-er, ex_r+er*2, ey+er], fill=(0,0,0))
        draw.line([ex_l+er*2, ey, ex_r-er*2, ey], fill=(0,0,0), width=max(1,r//20))
    else:
        draw.ellipse([ex_l-er, ey-er, ex_l+er, ey+er], fill=(0,0,0))
        draw.ellipse([ex_r-er, ey-er, ex_r+er, ey+er], fill=(0,0,0))

    # Рот
    my = cy + r//4
    mw = r//2
    if mood == "happy":
        draw.arc([cx-mw, my-mw//2, cx+mw, my+mw//2], start=0, end=180, fill=(0,0,0), width=max(2,r//15))
    elif mood == "sad":
        draw.arc([cx-mw, my, cx+mw, my+mw], start=180, end=360, fill=(0,0,0), width=max(2,r//15))
    elif mood == "surprised":
        draw.ellipse([cx-mw//3, my-mw//3, cx+mw//3, my+mw//3], fill=(0,0,0))
    else:
        draw.line([cx-mw, my+mw//4, cx+mw, my+mw//4], fill=(0,0,0), width=max(2,r//15))


def draw_fire_icon(draw, cx, cy, size):
    """Рисует иконку огня"""
    s = size
    # Основное пламя
    points = [
        (cx, cy - s),
        (cx + s//2, cy - s//3),
        (cx + s//3, cy),
        (cx + s*2//3, cy - s//4),
        (cx + s//4, cy + s//3),
        (cx - s//4, cy + s//3),
        (cx - s*2//3, cy - s//4),
        (cx - s//3, cy),
        (cx - s//2, cy - s//3),
    ]
    draw.polygon(points, fill=(255, 100, 0))
    # Центр
    inner = [
        (cx, cy - s//2),
        (cx + s//4, cy - s//6),
        (cx + s//5, cy + s//4),
        (cx - s//5, cy + s//4),
        (cx - s//4, cy - s//6),
    ]
    draw.polygon(inner, fill=(255, 230, 0))


def draw_star_icon(draw, cx, cy, r, color=(255, 215, 0)):
    """Рисует пятиконечную звезду"""
    points = []
    for i in range(10):
        angle = i * math.pi / 5 - math.pi / 2
        rad = r if i % 2 == 0 else r // 2
        points.append((cx + rad * math.cos(angle), cy + rad * math.sin(angle)))
    draw.polygon(points, fill=color, outline=(200, 150, 0), width=max(1, r//15))


def draw_lightning(draw, cx, cy, size, color=(255, 230, 0)):
    """Рисует молнию"""
    s = size
    points = [
        (cx + s//4, cy - s),
        (cx - s//6, cy - s//10),
        (cx + s//6, cy - s//10),
        (cx - s//4, cy + s),
    ]
    draw.polygon(points, fill=color, outline=(255,140,0), width=max(1,s//15))


def draw_heart(draw, cx, cy, size, color=(220, 40, 60)):
    """Рисует сердце"""
    r = size // 2
    # два круга + треугольник
    draw.ellipse([cx - r, cy - r//2, cx, cy + r//2], fill=color)
    draw.ellipse([cx, cy - r//2, cx + r, cy + r//2], fill=color)
    draw.polygon([(cx - r, cy), (cx + r, cy), (cx, cy + r + r//3)], fill=color)


def draw_skull(draw, cx, cy, size):
    """Рисует череп"""
    r = size // 2
    # Голова
    draw.ellipse([cx-r, cy-r, cx+r, cy+r//2], fill=(220,220,220), outline=(0,0,0), width=max(1,r//10))
    # Нижняя челюсть
    draw.rectangle([cx-r*3//4, cy, cx+r*3//4, cy+r//2], fill=(220,220,220))
    # Глаза
    ew = r//4
    draw.ellipse([cx-r//2-ew, cy-r//2-ew, cx-r//2+ew, cy-r//2+ew], fill=(50,50,50))
    draw.ellipse([cx+r//2-ew, cy-r//2-ew, cx+r//2+ew, cy-r//2+ew], fill=(50,50,50))
    # Нос
    draw.polygon([(cx, cy-ew), (cx-ew, cy+ew), (cx+ew, cy+ew)], fill=(180,180,180))
    # Зубы
    tw = r//4
    for i in range(3):
        tx = cx - r//2 + i * tw + tw//2
        draw.rectangle([tx - tw//3, cy+r//8, tx + tw//3, cy+r//2-2], fill=(50,50,50))


def draw_robot(draw, cx, cy, size):
    """Рисует робота"""
    s = size
    # Голова
    draw.rectangle([cx - s//2, cy - s//2, cx + s//2, cy + s//6],
                   fill=(150, 200, 220), outline=(80,80,80), width=max(1,s//20))
    # Антенна
    draw.line([cx, cy - s//2, cx, cy - s*3//4], fill=(80,80,80), width=max(2,s//15))
    draw.ellipse([cx-s//12, cy-s*3//4-s//12, cx+s//12, cy-s*3//4+s//12], fill=(255,50,50))
    # Глаза
    ew = s//8
    for ex in [cx - s//5, cx + s//5]:
        draw.rectangle([ex-ew, cy-s//4-ew, ex+ew, cy-s//4+ew], fill=(0,200,255))
    # Рот / панель
    draw.rectangle([cx - s//3, cy - s//12, cx + s//3, cy + s//8],
                   fill=(80,80,80), outline=(0,200,255), width=max(1,s//25))


def draw_diamond(draw, cx, cy, size, color=(0, 200, 255)):
    """Рисует алмаз"""
    s = size
    pts = [(cx, cy-s), (cx+s*2//3, cy-s//4), (cx+s//2, cy+s*3//4),
           (cx, cy+s), (cx-s//2, cy+s*3//4), (cx-s*2//3, cy-s//4)]
    draw.polygon(pts, fill=color, outline=(255,255,255), width=max(1,s//15))
    inner = [(cx, cy-s//2), (cx+s//3, cy-s//8), (cx+s//4, cy+s//3),
             (cx, cy+s//2), (cx-s//4, cy+s//3), (cx-s//3, cy-s//8)]
    draw.polygon(inner, fill=(150, 230, 255), outline=None)


# Словарь иконок
ICON_FUNCS = {
    "smiley_happy":    lambda d, cx, cy, s: draw_smiley(d, cx, cy, s, "happy", (255,220,0)),
    "smiley_sad":      lambda d, cx, cy, s: draw_smiley(d, cx, cy, s, "sad", (130,180,255)),
    "smiley_cool":     lambda d, cx, cy, s: draw_smiley(d, cx, cy, s, "cool", (255,200,0)),
    "smiley_dead":     lambda d, cx, cy, s: draw_smiley(d, cx, cy, s, "dead", (180,255,180)),
    "smiley_surprised":lambda d, cx, cy, s: draw_smiley(d, cx, cy, s, "surprised", (255,180,120)),
    "fire":            lambda d, cx, cy, s: draw_fire_icon(d, cx, cy, s),
    "star":            lambda d, cx, cy, s: draw_star_icon(d, cx, cy, s),
    "lightning":       lambda d, cx, cy, s: draw_lightning(d, cx, cy, s),
    "heart":           lambda d, cx, cy, s: draw_heart(d, cx, cy, s),
    "skull":           lambda d, cx, cy, s: draw_skull(d, cx, cy, s),
    "robot":           lambda d, cx, cy, s: draw_robot(d, cx, cy, s),
    "diamond":         lambda d, cx, cy, s: draw_diamond(d, cx, cy, s),
}


# ============================================================
#  КЛАСС
# ============================================================

class MemeGenerator:
    def __init__(self, output_dir="output/memes"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _draw_text_with_outline(self, draw, position, text, font,
                                 text_color=(255, 255, 255),
                                 outline_color=(0, 0, 0),
                                 outline_width=3):
        x, y = position
        for adj_x in range(-outline_width, outline_width + 1):
            for adj_y in range(-outline_width, outline_width + 1):
                if adj_x == 0 and adj_y == 0:
                    continue
                draw.text((x + adj_x, y + adj_y), text, font=font,
                         fill=outline_color, anchor="mm")
        draw.text((x, y), text, font=font, fill=text_color, anchor="mm")

    def _get_font(self, size=40):
        for path in ["arial.ttf",
                     "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                     "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
            try:
                return ImageFont.truetype(path, size)
            except:
                pass
        return ImageFont.load_default()

    def _make_base_image(self, width=800, height=600, bg=None):
        """Создаёт цветной фон с градиентом"""
        img = Image.new('RGB', (width, height))
        pixels = img.load()
        if bg is None:
            # Случайный градиент
            c1 = (random.randint(30,180), random.randint(30,180), random.randint(30,180))
            c2 = (random.randint(30,180), random.randint(30,180), random.randint(30,180))
        else:
            c1, c2 = bg, bg
        for x in range(width):
            for y in range(height):
                t = y / height
                r = int(c1[0]*(1-t) + c2[0]*t)
                g = int(c1[1]*(1-t) + c2[1]*t)
                b = int(c1[2]*(1-t) + c2[2]*t)
                pixels[x, y] = (r, g, b)
        return img

    def _draw_icon_on_image(self, img, icon_name=None, position="center"):
        """Рисует иконку на изображении"""
        draw = ImageDraw.Draw(img)
        w, h = img.size
        if icon_name is None:
            icon_name = random.choice(list(ICON_FUNCS.keys()))
        func = ICON_FUNCS.get(icon_name)
        if func is None:
            return img

        size = min(w, h) // 4
        if position == "center":
            cx, cy = w // 2, h // 2
        elif position == "top":
            cx, cy = w // 2, h // 4
        elif position == "bottom":
            cx, cy = w // 2, h * 3 // 4
        else:
            cx, cy = w // 2, h // 2

        func(draw, cx, cy, size)
        return img

    def create_meme(self, top_text="", bottom_text="",
                   style="classic", icon=None, save_name="meme.png"):
        """
        Создает мем c рандомным фоном, текстом и иконкой
        """
        width, height = 800, 600
        img = self._make_base_image(width, height)

        # Добавляем иконку по центру перед текстом
        if icon != "none":
            self._draw_icon_on_image(img, icon_name=icon, position="center")

        draw = ImageDraw.Draw(img)
        font_size = max(36, height // 10)
        font = self._get_font(font_size)

        top_position = (width // 2, int(height * 0.1))
        bottom_position = (width // 2, int(height * 0.9))

        if top_text:
            self._draw_text_with_outline(draw, top_position, top_text.upper(), font, outline_width=4)
        if bottom_text:
            self._draw_text_with_outline(draw, bottom_position, bottom_text.upper(), font, outline_width=4)

        if style == "deep_fried":
            img = self._apply_deep_fried_effect(img)
        elif style == "retro":
            img = self._apply_retro_style(img)

        output_path = self.output_dir / save_name
        img.save(output_path, "PNG")
        print(f"✅ Мем создан: {output_path} [{top_text} / {bottom_text}]")
        return output_path

    def _apply_deep_fried_effect(self, img):
        img = img.resize((img.width // 2, img.height // 2), Image.Resampling.LANCZOS)
        img = img.resize((img.width * 2, img.height * 2), Image.Resampling.NEAREST)
        img = ImageEnhance.Contrast(img).enhance(2.0)
        img = ImageEnhance.Color(img).enhance(1.5)
        img = img.filter(ImageFilter.GaussianBlur(radius=1))
        return img

    def _apply_retro_style(self, img):
        img = ImageEnhance.Sharpness(img).enhance(0.5)
        img = img.convert('RGB')
        pixels = img.load()
        w, h = img.size
        for x in range(w):
            for y in range(h):
                r, g, b = pixels[x, y]
                pixels[x, y] = (min(255, int(r*1.1)), min(255, int(g*1.05)), max(0, int(b*0.85)))
        img = ImageEnhance.Contrast(img).enhance(0.8)
        return img

    def create_demotivator(self, title="", subtitle="", icon=None, save_name="demotivator.png"):
        """Создает демотиватор с рисованной иконкой"""
        width, height = 800, 600
        base = self._make_base_image(width, height)

        if icon != "none":
            self._draw_icon_on_image(base, icon_name=icon, position="center")

        border_size = 30
        text_space = 120
        new_w = width + border_size * 2
        new_h = height + border_size * 2 + text_space

        result = Image.new('RGB', (new_w, new_h), (0, 0, 0))
        result.paste(base, (border_size, border_size))
        # Белая рамка
        draw = ImageDraw.Draw(result)
        draw.rectangle([border_size - 4, border_size - 4,
                        border_size + width + 4, border_size + height + 4],
                       outline=(255,255,255), width=3)

        font_big = self._get_font(30)
        font_small = self._get_font(20)
        text_y = height + border_size + 20

        if title:
            draw.text((new_w // 2, text_y), title.upper(),
                     font=font_big, fill=(255,255,255), anchor="mm")
        if subtitle:
            draw.text((new_w // 2, text_y + 50), subtitle,
                     font=font_small, fill=(180,180,180), anchor="mm")

        output_path = self.output_dir / save_name
        result.save(output_path, "PNG")
        print(f"✅ Демотиватор создан: {output_path}")
        return output_path


def demo_memes():
    """Демонстрация работы генератора мемов"""
    print("\n" + "="*50)
    print("ЧАСТЬ 1: ГЕНЕРАТОР МЕМОВ")
    print("="*50)

    gen = MemeGenerator()
    icons = list(ICON_FUNCS.keys())

    # 1. Классические мемы с разными текстами
    pairs = list(zip(MEME_TEXTS_TOP, MEME_TEXTS_BOTTOM))
    random.shuffle(pairs)

    styles = ["classic", "deep_fried", "retro"]
    style_labels = {"classic": "Классический", "deep_fried": "Deep Fried", "retro": "Ретро"}

    for i, (top, bot) in enumerate(pairs[:9]):
        style = styles[i % 3]
        icon = icons[i % len(icons)]
        gen.create_meme(top, bot, style=style, icon=icon,
                        save_name=f"{i+1:02d}_{style}_meme.png")

    # 2. Демотиваторы
    dt_pairs = list(zip(DEMOTIVATOR_TITLES, DEMOTIVATOR_SUBTITLES))
    for i, (title, sub) in enumerate(dt_pairs[:5]):
        icon = icons[(i + 3) % len(icons)]
        gen.create_demotivator(title, sub, icon=icon,
                                save_name=f"{i+10:02d}_demotivator.png")

    print(f"\n✅ Создано мемов: {9 + 5}")


if __name__ == "__main__":
    demo_memes()