def show_settings(theme, lang):
    print(f"{theme}: {lang}")

show_settings(theme="dark", lang="en")

def show_seetings(**kwargs):
    print(kwargs)
    for key, value in kwargs.items():
        print(f"{key}: {value}")
    print("="*20)

show_seetings(theme="dark", lang="en")
show_seetings(theme="dark", lang="en", size="medium")
show_seetings(width=640, height=480, ppi=3.2, size="medium")

config = {"width":640, "height":480, "ppi":3.2, "size":"medium"}
show_seetings(**config)

"""
если звездочка в определении функции, то собирает переданные именованные аргументы в словарь
если звездочка при вызове функции, то распаковывает элементы словаря и передает их по отдельности
"""

def log(event, *args, **kwargs):
    print("Event:", event)
    print("Extra position args:", args)
    print("Named args:", kwargs)
    print("=" * 20)


log(
    "start process",
    "python",
    3.14,
    "javascript",
    user="admin",
    level="info",
)
