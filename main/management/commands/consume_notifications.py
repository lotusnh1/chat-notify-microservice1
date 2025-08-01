# main/management/commands/consume_notifications.py
import pika
from django.conf import settings
from django.core.management.base import BaseCommand
from django.conf import settings

class Command(BaseCommand):
    help = 'Consume messages from RabbitMQ'

    def handle(self, *args, **kwargs):
        def callback(ch, method, properties, body):
            print(f"[x] Received: {body.decode()}")

        credentials = pika.PlainCredentials(settings.RABBITMQ_USER, settings.RABBITMQ_PASS)
        connection = pika.BlockingConnection(pika.ConnectionParameters(
            host=settings.RABBITMQ_HOST,
            port=settings.RABBITMQ_PORT,
            credentials=credentials
        ))

        channel = connection.channel()
        channel.exchange_declare(exchange='notifications_exchange', exchange_type='fanout')
        result = channel.queue_declare(queue='', exclusive=True)
        queue_name = result.method.queue
        channel.queue_bind(exchange='notifications_exchange', queue=queue_name)

        print('[*] Waiting for messages...')
        print("***************************************************************************************")
        channel.basic_consume(queue=queue_name, on_message_callback=callback, auto_ack=True)
        channel.start_consuming()
