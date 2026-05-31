import random
import uuid
from datetime import datetime
from faker import Faker

fake = Faker() #generates realistic fake data like names, UUIDs, adresses etc. 

#product catalog
PRODUCTS = [
    {"id": "P001", "name": "Milk", "category": "dairy"},
    {"id": "P002", "name": "Bread", "category": "bakery"},
    {"id": "P003", "name": "Eggs", "category": "dairy"},
    {"id": "P004", "name": "Chicken", "category": "meat"},
    {"id": "P005", "name": "Rice", "category": "grains"},
    {"id": "P006", "name": "Apples", "category": "produce"},
    {"id": "P007", "name": "Pasta", "category": "grains"},
    {"id": "P008", "name": "Cheese", "category": "dairy"},
]

PAYMENT_METHODS = ["card", "cash", "vipps", "apple_pay"]
COURIERS = ["courier_A", "courier_B", "courier_C", "courier_D"]

def generate_order_event(): 
    product = random.choice(PRODUCTS) #pick a random product from the catalog 

    return { #return a dictionary representing one order event 
        "event_type": "order_created", 
        "timestamp": datetime.utcnow().isoformat(), #time
        "order_id": str(uuid.uuid4()), #unique id for order
        "customer_id": fake.uuid4(), #fake customer id
        "product_id": product["id"], 
        "product_name": product["name"], 
        "category": product["category"],
        "quantity": random.randint(1, 10), #random quantity between 1 and 10
        "total_price": round(random.uniform(5.0, 200.0), 2), #random price between 5 and 200
    }

def generate_payment_event(order_id): 
    #linked to an order via order_id
    return {
        "event_type": "payment_processed",
        "timestamp": datetime.utcnow().isoformat(), 
        "order_id": order_id, 
        "amount": round(random.uniform(5.0, 200.0), 2), 
        "method": random.choice(PAYMENT_METHODS), 
        "status": "failed" if random.random() < 0.05 else "success", #5% chance of failure
        "processing_time_ms": random.randint(50, 2000), #random processing time between 50ms and 2000ms
    }

def generate_inventory_event(): 
    product = random.choice(PRODUCTS)
    stock = random.randint(0, 200) #random stock level between 0 and 200

    return {
        "event_type": "inventory_updated", 
        "timestamp": datetime.utcnow().isoformat(), 
        "product_id": product["id"],
        "product_name": product["name"],
        "stock_level": stock, 
        "alert": stock < 20,
        "warehouse": random.choice(["WH-Oslo", "WH-Bergen", "WH-Trondheim"]),
    }

def generate_delivery_event(order_id): 
    return {
        "event_type": "delivery_completed", 
        "timestamp": datetime.utcnow().isoformat(), 
        "order_id": order_id, #links back to the original order
        "courier_id": random.choice(COURIERS),
        "duration_minutes": random.randint(15, 120), #random delivery time between 15 and 120 minutes
        "status": "delivered",
    }