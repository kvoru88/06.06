"""
ЧАСТЬ 2: Генератор аватаров
- Разнообразные тексты (имена/инициалы/ники)
- Рисованные смайлики и иконки через PIL
- Разные стили
"""

from PIL import Image, ImageDraw, ImageFont
import random
import math
from pathlib import Path


# ============================================================
#  БАНК ПОЛЬЗОВАТЕЛЕЙ
# ============================================================
AVATAR_USERS = [
    ("ТМ",  "Тимур",   "Тимур Манушин"),
    ("АА",  "Альмир",  "Альмир Акимов"),
    ("ЖЖ",  "Жарас",   "Жарас Жагипаров"),
    ("ДК",  "Данил",  "Данил Лаптев"),
    ("МС",  "Андрей", "Газиев Андрей"),
    ("АБ",  "Адиль",   "Адиль Айтмолда"),
    ("НО",  "Бекзат",   "Бекзат Сактапберген"),
    ("СЕ",  "Кайсар",  "Кайсар Амангелды"),
]

# Ники / иконные надписи для аватаров
AVATAR_NICKNAMES = [
    "kvoru", "exteption", "s1nxxs", "adiladbd", "iwsyyrnwya", "scarecrow", "cipa", "otsukiwe",
    "☆★", "♛♛", "◆◇", "▲▼", "⚡⚡", "♥♥", "✦✦", "❄❄",
]


# ============================================================
#  РИСОВАННЫЕ СМАЙЛИКИ И ИКОНКИ (те же утилиты что и в meme_generator)
# ============================================================

def draw_smiley(draw, cx, cy, r, mood="happy", color=(255, 220, 0)):
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color, outline=(0,0,0), width=max(2, r//15))
    ey = cy - r//4
    ex_l = cx - r//3
    ex_r = cx + r//3
    er = max(2, r//8)
    if mood == "cool":
        draw.rectangle([ex_l-er*2, ey-er, ex_l+er*2, ey+er], fill=(0,0,0))
        draw.rectangle([ex_r-er*2, ey-er, ex_r+er*2, ey+er], fill=(0,0,0))
        draw.line([ex_l+er*2, ey, ex_r-er*2, ey], fill=(0,0,0), width=max(1,r//20))
    elif mood == "star_eyes":
        for ex, ey2 in [(ex_l, ey), (ex_r, ey)]:
            pts = []
            for i in range(10):
                a = i * math.pi / 5 - math.pi/2
                rd = er if i%2==0 else er//2+1
                pts.append((ex + rd*math.cos(a), ey2 + rd*math.sin(a)))
            draw.polygon(pts, fill=(255,215,0))
    else:
        draw.ellipse([ex_l-er, ey-er, ex_l+er, ey+er], fill=(0,0,0))
        draw.ellipse([ex_r-er, ey-er, ex_r+er, ey+er], fill=(0,0,0))
    my = cy + r//4
    mw = r//2
    if mood in ("happy", "star_eyes"):
        draw.arc([cx-mw, my-mw//2, cx+mw, my+mw//2], start=0, end=180, fill=(0,0,0), width=max(2,r//15))
    elif mood == "sad":
        draw.arc([cx-mw, my, cx+mw, my+mw], start=180, end=360, fill=(0,0,0), width=max(2,r//15))
    elif mood == "cool":
        draw.line([cx-mw, my+mw//4, cx+mw, my+mw//4], fill=(0,0,0), width=max(2,r//15))
    else:
        draw.arc([cx-mw, my-mw//2, cx+mw, my+mw//2], start=0, end=180, fill=(0,0,0), width=max(2,r//15))


def draw_cat_face(draw, cx, cy, r, color=(255,165,80)):
    """Мордочка кота"""
    draw.ellipse([cx-r, cy-r, cx+r, cy+r], fill=color, outline=(0,0,0), width=max(2,r//15))
    # Уши
    ear_pts_l = [(cx-r, cy-r), (cx-r+r//3, cy-r-r//3), (cx-r//3, cy-r//2)]
    ear_pts_r = [(cx+r, cy-r), (cx+r-r//3, cy-r-r//3), (cx+r//3, cy-r//2)]
    draw.polygon(ear_pts_l, fill=color, outline=(0,0,0), width=max(1,r//20))
    draw.polygon(ear_pts_r, fill=color, outline=(0,0,0), width=max(1,r//20))
    # Глаза — вертикальные эллипсы
    ew = max(2,r//8)
    for ex in [cx-r//3, cx+r//3]:
        draw.ellipse([ex-ew//2, cy-r//4-ew, ex+ew//2, cy-r//4+ew], fill=(50,180,50))
        draw.ellipse([ex-ew//4, cy-r//4-ew+2, ex+ew//4, cy-r//4+ew-2], fill=(0,0,0))
    # Нос
    draw.polygon([(cx, cy-r//12), (cx-r//10, cy+r//12), (cx+r//10, cy+r//12)], fill=(255,120,120))
    # Усы
    w = max(1, r//20)
    draw.line([cx-r//3, cy+r//8, cx-r*3//4, cy], fill=(0,0,0), width=w)
    draw.line([cx-r//3, cy+r//8, cx-r*3//4, cy+r//4], fill=(0,0,0), width=w)
    draw.line([cx+r//3, cy+r//8, cx+r*3//4, cy], fill=(0,0,0), width=w)
    draw.line([cx+r//3, cy+r//8, cx+r*3//4, cy+r//4], fill=(0,0,0), width=w)


def draw_alien(draw, cx, cy, r):
    """Инопланетянин"""
    # Голова овальная
    draw.ellipse([cx-r*3//4, cy-r, cx+r*3//4, cy+r*2//3], fill=(100,200,100), outline=(0,100,0), width=max(2,r//15))
    # Большие глаза
    ew = r//3
    for ex in [cx-r//3, cx+r//3]:
        draw.ellipse([ex-ew, cy-r//3-ew//2, ex+ew, cy-r//3+ew*3//2], fill=(0,0,0))
        draw.ellipse([ex-ew//4, cy-r//3, ex+ew//4, cy-r//3+ew], fill=(80,80,255))
    # Рот — тонкая линия
    draw.arc([cx-r//3, cy+r//6, cx+r//3, cy+r//2], start=0, end=180, fill=(0,100,0), width=max(2,r//20))
    # Антенна
    draw.line([cx, cy-r, cx-r//4, cy-r-r//3], fill=(0,150,0), width=max(2,r//20))
    draw.ellipse([cx-r//4-r//12, cy-r-r//3-r//12, cx-r//4+r//12, cy-r-r//3+r//12], fill=(255,100,100))


def draw_pumpkin(draw, cx, cy, r):
    """Тыква/Halloween"""
    # Тело — оранжевые сегменты
    for dx in [-r//3, 0, r//3]:
        draw.ellipse([cx+dx-r//3, cy-r, cx+dx+r//3, cy+r*2//3], fill=(220,100,0))
    # Черная полоса посередине
    draw.rectangle([cx-r*2//3, cy-r+5, cx+r*2//3, cy+r*2//3-5], fill=(0,0,0,0))
    # Ножка
    draw.rectangle([cx-r//10, cy-r-r//5, cx+r//10, cy-r], fill=(50,120,0))
    # Лицо — вырезы (нарисуем темным)
    ew = r//5
    for ex in [cx-r//3, cx+r//3]:
        tri = [(ex, cy-r//4-ew), (ex-ew, cy-r//4+ew), (ex+ew, cy-r//4+ew)]
        draw.polygon(tri, fill=(0,0,0))
    mouth = [(cx-r//2, cy+r//6), (cx-r//4, cy+r//3), (cx, cy+r//8),
             (cx+r//4, cy+r//3), (cx+r//2, cy+r//6), (cx+r//3, cy+r//2),
             (cx-r//3, cy+r//2)]
    draw.polygon(mouth, fill=(0,0,0))


def draw_crown(draw, cx, cy, size, color=(255, 215, 0)):
    """Корона"""
    s = size
    # Основание
    draw.rectangle([cx-s, cy, cx+s, cy+s*2//3], fill=color, outline=(200,150,0), width=max(1,s//15))
    # Зубцы
    pts = [
        (cx-s, cy), (cx-s, cy-s), (cx-s//3, cy-s//3),
        (cx, cy-s), (cx+s//3, cy-s//3), (cx+s, cy-s), (cx+s, cy)
    ]
    draw.polygon(pts, fill=color, outline=(200,150,0), width=max(1,s//15))
    # Камни
    for gem_x, gem_color in [(cx, (255,50,50)), (cx-s*2//3, (50,100,255)), (cx+s*2//3, (50,200,50))]:
        r = max(3, s//8)
        draw.ellipse([gem_x-r, cy+s//6-r, gem_x+r, cy+s//6+r], fill=gem_color)


# Словарь иконок для аватаров
AVATAR_ICONS = {
    "smiley":      lambda d,cx,cy,r: draw_smiley(d,cx,cy,r,"happy",(255,220,0)),
    "smiley_cool": lambda d,cx,cy,r: draw_smiley(d,cx,cy,r,"cool",(255,200,0)),
    "smiley_stars":lambda d,cx,cy,r: draw_smiley(d,cx,cy,r,"star_eyes",(255,220,80)),
    "smiley_sad":  lambda d,cx,cy,r: draw_smiley(d,cx,cy,r,"sad",(130,180,255)),
    "cat":         lambda d,cx,cy,r: draw_cat_face(d,cx,cy,r),
    "alien":       lambda d,cx,cy,r: draw_alien(d,cx,cy,r),
    "pumpkin":     lambda d,cx,cy,r: draw_pumpkin(d,cx,cy,r),
    "crown":       lambda d,cx,cy,r: draw_crown(d,cx,cy,r),
}


class AvatarGenerator:
    def __init__(self, output_dir="output/avatars"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def _get_font(self, size=60):
        for path in ["arial.ttf",
                     "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                     "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
            try:
                return ImageFont.truetype(path, size)
            except:
                pass
        return ImageFont.load_default()

    def _rand_color(self, lo=60, hi=220):
        return (random.randint(lo,hi), random.randint(lo,hi), random.randint(lo,hi))

    def _contrasting(self, bg):
        r,g,b = bg
        return (0,0,0) if (0.299*r+0.587*g+0.114*b) > 128 else (255,255,255)

    # ---- стили ----

    def simple_avatar(self, initials="AB", size=200, save_name="avatar_simple.png"):
        """Цвет + инициалы"""
        bg = self._rand_color()
        img = Image.new('RGB', (size, size), bg)
        draw = ImageDraw.Draw(img)
        tc = self._contrasting(bg)
        font = self._get_font(size // 3)
        draw.text((size//2, size//2), initials, font=font, fill=tc, anchor="mm")
        path = self.output_dir / save_name
        img.save(path, "PNG")
        print(f"✅ Простой аватар: {path}")
        return path

    def icon_avatar(self, initials="AB", size=200, icon_name=None, save_name="avatar_icon.png"):
        """Аватар с рисованной иконкой"""
        if icon_name is None:
            icon_name = random.choice(list(AVATAR_ICONS.keys()))

        bg = self._rand_color(30, 160)
        img = Image.new('RGB', (size, size), bg)
        draw = ImageDraw.Draw(img)

        # Рисуем иконку
        cx, cy = size//2, size//2
        r = size//3
        AVATAR_ICONS[icon_name](draw, cx, cy, r)

        # Инициалы снизу — маленькие
        font = self._get_font(size // 6)
        draw.text((size//2, size - size//8), initials, font=font,
                  fill=(255,255,255), anchor="mm",
                  stroke_width=max(1, size//60), stroke_fill=(0,0,0))

        path = self.output_dir / save_name
        img.save(path, "PNG")
        print(f"✅ Icon аватар [{icon_name}]: {path}")
        return path

    def geometric_avatar(self, initials="AB", size=200,
                         shape="circle", save_name="avatar_geometric.png"):
        bg = self._rand_color(50, 200)
        fg = (255-bg[0], 255-bg[1], 255-bg[2])
        img = Image.new('RGB', (size, size), bg)
        draw = ImageDraw.Draw(img)
        c = size//2
        r = (size - 60) // 2
        if shape == "circle":
            draw.ellipse([c-r, c-r, c+r, c+r], fill=fg)
        elif shape == "square":
            draw.rectangle([c-r, c-r, c+r, c+r], fill=fg)
        elif shape == "triangle":
            draw.polygon([(c, c-r), (c-r, c+r), (c+r, c+r)], fill=fg)
        elif shape == "star":
            pts = []
            for i in range(10):
                a = i*math.pi/5
                rd = r if i%2==0 else r//2
                pts.append((c+rd*math.sin(a), c-rd*math.cos(a)))
            draw.polygon(pts, fill=fg)
        font = self._get_font(size//3)
        draw.text((c, c), initials, font=font, fill=self._contrasting(fg), anchor="mm")
        path = self.output_dir / save_name
        img.save(path, "PNG")
        print(f"✅ Геометрический [{shape}]: {path}")
        return path

    def cyberpunk_avatar(self, initials="AB", size=200, save_name="avatar_cyberpunk.png"):
        img = Image.new('RGB', (size, size), (10, 10, 30))
        draw = ImageDraw.Draw(img)
        neons = [(255,0,127),(0,255,255),(255,0,255),(0,255,127),(255,200,0)]
        mc = random.choice(neons)
        c = size//2
        r = size//3
        for i in range(5,0,-1):
            rd = r+i*3
            col = tuple(max(0,x-i*30) for x in mc)
            draw.ellipse([c-rd,c-rd,c+rd,c+rd], outline=col, width=2)
        draw.ellipse([c-r,c-r,c+r,c+r], fill=mc)
        font = self._get_font(size//3)
        draw.text((c,c), initials, font=font, fill=(0,0,0), anchor="mm")
        path = self.output_dir / save_name
        img.save(path, "PNG")
        print(f"✅ Cyberpunk аватар: {path}")
        return path

    def pixel_art_avatar(self, initials="AB", size=200, save_name="avatar_pixel.png"):
        gs = 10
        ps = size // gs
        pattern = []
        for y in range(gs):
            row = [random.random()>0.5 for _ in range(gs//2)]
            row.extend(reversed(row))
            pattern.append(row)
        colors = [random.randint(100,200) for _ in range(3)]
        img = Image.new('RGB', (size,size),(240,240,240))
        draw = ImageDraw.Draw(img)
        for y in range(gs):
            for x in range(gs):
                if pattern[y][x]:
                    draw.rectangle([x*ps,y*ps,(x+1)*ps,(y+1)*ps], fill=tuple(colors))
        font = self._get_font(size//4)
        draw.text((size//2,size//2), initials, font=font, fill=(0,0,0), anchor="mm")
        path = self.output_dir / save_name
        img.save(path,"PNG")
        print(f"✅ Pixel-art аватар: {path}")
        return path

    def magic_avatar(self, initials="AB", size=200, save_name="avatar_magic.png"):
        img = Image.new('RGB',(size,size))
        pixels = img.load()
        for x in range(size):
            for y in range(size):
                dx = x-size//2; dy = y-size//2
                dist = math.sqrt(dx*dx+dy*dy)/(size//2)
                hue = (dist + x/size) % 1.0
                c = dist
                xc = c*(1-abs((hue*6)%2-1))
                m = 1-c
                if hue<1/6: r,g,b=c,xc,0
                elif hue<2/6: r,g,b=xc,c,0
                elif hue<3/6: r,g,b=0,c,xc
                elif hue<4/6: r,g,b=0,xc,c
                elif hue<5/6: r,g,b=xc,0,c
                else: r,g,b=c,0,xc
                pixels[x,y]=(int((r+m)*255),int((g+m)*255),int((b+m)*255))
        draw=ImageDraw.Draw(img)
        c=size//2; r=size//3
        pts=[]
        for i in range(10):
            a=i*math.pi/5-math.pi/2
            rd=r if i%2==0 else int(r*0.4)
            pts.append((c+rd*math.cos(a),c+rd*math.sin(a)))
        draw.polygon(pts,outline=(255,255,255),width=3)
        font=self._get_font(size//4)
        draw.text((c,c),initials,font=font,fill=(255,255,255),anchor="mm")
        path=self.output_dir/save_name
        img.save(path,"PNG")
        print(f"✅ Магический аватар: {path}")
        return path

    def minimalist_avatar(self, initials="AB", size=200, save_name="avatar_minimalist.png"):
        bg = random.choice([(240,240,240),(40,40,40)])
        tc = (40,40,40) if bg[0]>128 else (240,240,240)
        img = Image.new('RGB',(size,size),bg)
        draw = ImageDraw.Draw(img)
        c=size//2; r=size//3
        draw.ellipse([c-r,c-r,c+r,c+r],outline=tc,width=3)
        font=self._get_font(size//2)
        draw.text((c,c),initials,font=font,fill=tc,anchor="mm")
        path=self.output_dir/save_name
        img.save(path,"PNG")
        print(f"✅ Минималист аватар: {path}")
        return path

    def rpg_guild_avatar(self, initials="AB", size=200, save_name="avatar_rpg.png"):
        img=Image.new('RGB',(size,size),(20,20,30))
        draw=ImageDraw.Draw(img)
        c=size//2
        sw=size*0.6; sh=size*0.8
        pts=[(c-sw//2,c-sh//2),(c+sw//2,c-sh//2),
             (c+sw//3,c+sh//2),(c-sw//3,c+sh//2)]
        gold=(255,215,0)
        draw.polygon(pts,fill=(200,100,50),outline=gold,width=3)
        for dx,dy in [(-30,-30),(30,-30),(0,0),(-30,30),(30,30)]:
            draw.rectangle([c+dx-5,c+dy-5,c+dx+5,c+dy+5],fill=gold)
        font=self._get_font(size//3)
        draw.text((c,c),initials,font=font,fill=gold,anchor="mm")
        path=self.output_dir/save_name
        img.save(path,"PNG")
        print(f"✅ RPG аватар: {path}")
        return path


def demo_avatars():
    print("\n" + "="*50)
    print("ЧАСТЬ 2: ГЕНЕРАТОР АВАТАРОВ")
    print("="*50)

    gen = AvatarGenerator()
    icon_names = list(AVATAR_ICONS.keys())

    for idx, (initials, short_name, full_name) in enumerate(AVATAR_USERS):
        print(f"\n👤 Аватары для {full_name}:")
        base = f"{idx+1:02d}"
        gen.simple_avatar(initials, save_name=f"{base}_simple_{initials}.png")
        gen.geometric_avatar(initials, shape="circle",   save_name=f"{base}_circle_{initials}.png")
        gen.geometric_avatar(initials, shape="star",     save_name=f"{base}_star_{initials}.png")
        gen.cyberpunk_avatar(initials,                   save_name=f"{base}_cyber_{initials}.png")
        gen.pixel_art_avatar(initials,                   save_name=f"{base}_pixel_{initials}.png")
        gen.magic_avatar(initials,                       save_name=f"{base}_magic_{initials}.png")
        gen.minimalist_avatar(initials,                  save_name=f"{base}_minimal_{initials}.png")
        gen.rpg_guild_avatar(initials,                   save_name=f"{base}_rpg_{initials}.png")
        # Аватар с рисованной иконкой
        icon = icon_names[idx % len(icon_names)]
        gen.icon_avatar(initials, icon_name=icon, save_name=f"{base}_icon_{icon}_{initials}.png")

    # Дополнительно — аватары с никами
    print("\n🎭 Аватары с никами и иконками:")
    for i, nick in enumerate(AVATAR_NICKNAMES[:8]):
        icon = icon_names[i % len(icon_names)]
        gen.icon_avatar(nick, icon_name=icon, size=200, save_name=f"nick_{i+1:02d}_{nick.strip()}.png")


if __name__ == "__main__":
    demo_avatars()