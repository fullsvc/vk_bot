import os
from dotenv import load_dotenv


load_dotenv()

vk_api_token = os.getenv("VK_API_TOKEN")
vk_group_id = int(os.getenv("VK_GROUP_ID"))