from vk_api.keyboard import VkKeyboard, VkKeyboardColor


def main_keyboard() -> str:
    """ Базовая клавитатура """
    keyboard = VkKeyboard(one_time=False, inline=False)
    keyboard.add_button("О нас", color=VkKeyboardColor.PRIMARY)
    return keyboard.get_keyboard()