import telebot

import config


bot = telebot.TeleBot(config.token)


class DeltaForceLoadout:
    def __init__(self, operator, weapon, mode):
        self.operator = operator
        self.weapon = weapon
        self.mode = mode

    def get_info(self):
        return (
            f"Оператор: {self.operator}\n"
            f"Основное оружие: {self.weapon}\n"
            f"Режим: {self.mode}"
        )


@bot.message_handler(commands=["loadout"])
def delta_force_loadout(message):
    loadout = DeltaForceLoadout(
        "Штурмовик",
        "Автоматическая винтовка",
        "Warfare"
    )
    result = loadout.get_info()
    bot.reply_to(message, f"Набор для новичка в Delta Force:\n\n{result}")


@bot.message_handler(commands=["start", "guide", "newbie"])
def beginner_guide(message):
    guide = (
        "Привет! Вот короткий маршрут для новичка в Delta Force:\n\n"
        "• Warfare - большие PvP-сражения с возрождениями. Хороший выбор, "
        "чтобы освоить стрельбу, классы и технику без риска потерять снаряжение.\n"
        "• Operations - PvPvE-рейды: собирай добычу и эвакуируйся. Начни с "
        "доступного снаряжения, выбирай карту с низким уровнем риска, играй рядом "
        "с отрядом и сначала изучи точки эвакуации. Сложные карты оставь на потом.\n"
        "• Black Hawk Down - сюжетная кампания, если хочется освоить управление "
        "в более спокойном темпе.\n\n"
        "Для первых матчей попробуй Warfare. Если идёшь в Operations - не "
        "задерживайся с добычей и заранее планируй эвакуацию. Карты и доступные "
        "режимы могут меняться; проверяй очередь и ротацию в игре."
    )
    bot.reply_to(message, guide)


@bot.message_handler(content_types=["text"])
def echo(message):
    if message.text.startswith("/"):
        return
    bot.reply_to(message, message.text)


bot.set_my_commands([
    telebot.types.BotCommand("start", "Краткий гид по Delta Force"),
    telebot.types.BotCommand("guide", "Путеводитель для новичка"),
    telebot.types.BotCommand("newbie", "Советы новичку"),
    telebot.types.BotCommand("loadout", "Набор снаряжения для новичка"),
])


bot.infinity_polling()
