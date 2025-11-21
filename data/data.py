import random
from pathlib import Path

auth_path_exp = '/signin'
main_path_exp = '/recipes'


recipe_name = 'Вкусный ням'

description_text = f"Тут должно быть описание самого вкусного рецепта"
random_number = random.randint(10, 1001)

# Папка data
APP_DIR = Path(__file__).parent

# Абсолютный путь к картинке в папке assets
path = str(
    APP_DIR.parent / "assets" / "there-is-cat-that-is-sitting-pan-table-generative-ai_900814-4059.jpg"
)