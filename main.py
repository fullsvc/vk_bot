import logging

from vk_api import VkApi
from vk_api.bot_longpoll import VkBotEventType, VkBotLongPoll

from config.config import vk_api_token, vk_group_id
from app.keyboards.reply import main_keyboard
from app.sevices.utils import common_answer, get_user_name, send_answer

logging.basicConfig(format="[%(asctime)s]-%(levelname)s :: %(message)s", datefmt="%Y-%m-%d %H:%M", level=logging.INFO)

session = VkApi(token=vk_api_token)
vk = session.get_api()
longpoll = VkBotLongPoll(session, vk_group_id)
logging.info(f"bot started, group_id={vk_group_id}")

common_keyboard = main_keyboard()

for event in longpoll.listen():
    if event.type != VkBotEventType.MESSAGE_NEW:
        continue
    
    message = event.object.message
    chat_id = message["peer_id"]
    user_id = message["from_id"]
    user_name = get_user_name(vk=vk, user_id=user_id)
    text = message.get("text", "")
    lower_text = text.lower()
    logging.info(f"event: chat_id={chat_id}, user_id={user_id}, text={text!r}")

    if chat_id != user_id:
        continue

    if lower_text in {"/start", "start", "старт", "menu", "меню"}:
        send_answer(
                vk=vk,
                chat_id=chat_id,
                text=(
                    f"Привет, {user_name}! Я - тестовый бот.\n"
                    "Можешь что-нибудь мне написать или нажать на кнопку."
                ),
                keyboard=common_keyboard,
        )
        continue

    if lower_text =="о нас":
        send_answer(
                vk=vk,
                chat_id=chat_id,
                text="«Мы на курсе!»",
                keyboard=common_keyboard,
        )
        continue

    answer = common_answer(text)
    send_answer(vk=vk, chat_id=chat_id, text=answer, keyboard=common_keyboard)