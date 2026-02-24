from confluent_kafka import Producer
import uuid
import json

#producer config
producer_config =({'bootstrap.servers': 'localhost:9092'})

producer = Producer(producer_config)

def delivery_report(err, msg):
    if err:
        print(f'delivery failed: {err}')
    else:
        print(f'delivered  {msg.value().decode("utf-8")}')
        print(dir(msg))


### creating order
order = {
    'order_id': str(uuid.uuid4()),
    'user': 'kenji',
    'item': 'yogurt bowl',
    'quantity': 10

}

##encoding order for kafka
value =json.dumps(order).encode('utf-8')

### sending order to kafka
producer.produce(topic='orders', value=value, callback=delivery_report)
producer.flush()