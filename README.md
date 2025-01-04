# README #

## Rabbit MQ Docs
https://www.rabbitmq.com/tutorials

### Admin UI ###
URL: http://localhost:15672 \
Login: guest \
Pass: guest

### Send Message to RabbitMQ ###
`
docker run --rm -it --net=rabbitmq_default -e MQ_HOST=rabbitmq backend:local python src/send.py
`
