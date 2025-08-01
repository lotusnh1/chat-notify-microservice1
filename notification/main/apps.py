from django.apps import AppConfig
from django.conf import settings
import pika


class MainConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'main'

