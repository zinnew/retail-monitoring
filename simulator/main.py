import time
import random 
from events import generate_order_event, generate_payment_event, generate_inventory_event, generate_delivery_event

import sys
sys.path.append('..')
from ingestion.elastic_client import send_event

def run(): 
    print("Starting retail event simulator...")
    while True: 
        order = generate_order_event()
        send_event(order)

        payment = generate_payment_event(order["order_id"])
        send_event(payment)

        inventory = generate_inventory_event()
        send_event(inventory)

        if random.random() < 0.7:
            delivery = generate_delivery_event(order["order_id"])
            send_event(delivery)

        time.sleep(random.uniform(0.5, 2.0))

if __name__ == "__main__":
    run()