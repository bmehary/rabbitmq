#!/usr/bin/env python
import pika, os

mq_host = os.environ['MQ_HOST']

connection = pika.BlockingConnection(pika.ConnectionParameters(host=mq_host))
channel = connection.channel()

channel.queue_declare(queue='hello')

channel.basic_publish(exchange='', routing_key='hello', body='Hello World!')
print(" [x] Sent 'Hello World!'")
connection.close()