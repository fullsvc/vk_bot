import random
from vk_api.vk_api import VkApiMethod

def send_answer(
            vk: VkApiMethod,
            chat_id: int,
            text: str,
            keyboard: str | None = None,
) -> None:
    """
    Ответы пользователю

        params:
            : vk: экземпляр VkApi
            : chat_id: ID чата для отправления ответа
            : text: текст сообщения от пользователя
            : keyboard: клавиатура для отображения пользователю
    """

    data = {
        'peer_id': chat_id,
        'message': text,
        'random_id': random.randint(1, 2_147_483_647),
    }

    if keyboard:
        data['keyboard'] = keyboard

    vk.messages.send(**data)


def common_answer(text: str) -> str:
    """
    Базовые ответы пользователю

        params:
            : text: текст сообщения от пользователя
    """

    text_lower = text.strip().lower()

    if text_lower == 'привет':
        return 'Привет!'
    
    return f'Вы написали: {text}'


def get_user_name(vk: VkApiMethod, user_id: int) -> str:
    """
    Получение мени пользователя

        params:
            : vk: экземпляр VkApi
            : user_id: ID пользователя
    """
    users = vk.users.get(user_ids=[user_id])
    if not users:
        return 'Пользователь'
    first_name = users[0].get('first_name', '')
    return first_name or 'Пользователь'