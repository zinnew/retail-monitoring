import sys
sys.path.append('..')
import random

from events import generate_order_event, generate_payment_event, generate_inventory_event, generate_delivery_event
from ingestion.elastic_client import send_event

def bulk_generate(n=5000): 
    """
    Generates n batches of events all at once with no delay. 
    Each batch consists of:
        - order
        - payment linked to order 
        - inventory update for a random product
        - 70% chance of delivery linked to order
    Used to to quickly populate Elasticsearch with enough data for testing and development.
    """
    print(f"Generating {n} events...")
    for i in range(n): 
        order = generate_order_event()
        send_event(order)

        payment = generate_payment_event(order["order_id"])
        send_event(payment)

        inventory = generate_inventory_event()
        send_event(inventory)

        if random.random() < 0.7: 
            delivery = generate_delivery_event(order["order_id"])
            send_event(delivery)

        if i % 100 == 0:
            print(f"Progress: {i}/{n} batches sent")

    print("DONE")

if __name__ == "__main__":
    bulk_generate(5000)