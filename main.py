"""
ГЛАВНЫЙ ФАЙЛ ПРОЕКТА
Запуск всех генераторов + создание галереи
"""
import os, sys, json
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from meme_generator import MemeGenerator, demo_memes
from textures import TextureGenerator, demo_textures
from avatar_generator import AvatarGenerator, demo_avatars
from filters import ImageFilters, demo_filters


def print_header(title):
    print("\n" + "="*70)
    print(f"  🎨 {title}")
    print("="*70)


def collect_gallery_data():
    """Собирает все сгенерированные файлы и создаёт JSON для галереи"""
    output_dir = Path("output")
    categories = {
        "memes":    {"label": "Мемы",     "icon": "😂"},
        "textures": {"label": "Текстуры", "icon": "🎨"},
        "avatars":  {"label": "Аватары",  "icon": "👤"},
        "filtered": {"label": "Фильтры",  "icon": "🎭"},
    }
    gallery = {}
    for cat, meta in categories.items():
        folder = output_dir / cat
        files = sorted(folder.glob("*.png")) if folder.exists() else []
        gallery[cat] = {
            "label": meta["label"],
            "icon": meta["icon"],
            "images": [str(f) for f in files]
        }
        print(f"   • {meta['label']}: {len(files)} файлов")

    # Сохраняем JSON рядом с index.html
    json_path = Path("web") / "gallery_data.json"
    Path("web").mkdir(exist_ok=True)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(gallery, f, ensure_ascii=False, indent=2)
    print(f"\n✅ gallery_data.json создан: {json_path}")
    return gallery


def main():
    print_header("ГЕНЕРАТОР ИЗОБРАЖЕНИЙ ЧЕРЕЗ PIL")

    print_header("ЧАСТЬ 1: ГЕНЕРАЦИЯ ИЗОБРАЖЕНИЙ И МЕМОВ")
    demo_memes()
    demo_textures()

    print_header("ЧАСТЬ 2: АВАТАРЫ И ФИЛЬТРЫ")
    demo_avatars()
    demo_filters()

    print_header("ЧАСТЬ 3: HTML-ГАЛЕРЕЯ")
    print("\n📊 Собираю данные для галереи...")
    collect_gallery_data()

    print_header("✅ ПРОЕКТ ЗАВЕРШЕН")
    print("""
📁 Выходные файлы:
   output/memes/    — Мемы
   output/textures/ — Процедурные текстуры
   output/avatars/  — Аватарки
   output/filtered/ — Отфильтрованные изображения

🌐 Откройте web/index.html в браузере (рядом с папкой output/)
    """)


if __name__ == "__main__":
    main()