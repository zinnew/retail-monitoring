import random
import uuid
from datetime import datetime
from faker import Faker

fake = Faker()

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
    product = random.choice(PRODUCTS)
    return {
        "event_type": "order_created", 
        "timestamp": datetime.utcnow().isoformat(), 
        "order_id": str(uuid.uuid4()), 
        "customer_id": fake.uuid4(), 
        "product_id": product["id"], 
        "product_name": product["name"], 
        "category": product["category"],
        "quantity": random.randint(1, 10),
        "total_price": round(random.uniform(5.0, 200.0), 2),
    }

def generate_payment_event(order_id): 
    return {
        "event_type": "payment_processed",
        "timestamp": datetime.utcnow().isoformat(), 
        "order_id": order_id, 
        "amount": round(random.uniform(5.0, 200.0), 2), 
        "method": random.choice(PAYMENT_METHODS), 
        "status": "failed" if random.random() < 0.05 else "success",
        "processing_time_ms": random.randint(50, 2000),
    }

def generate_inventory_event(): 
    product = random.choice(PRODUCTS)
    stock = random.randint(0, 200)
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
        "order_id": order_id,
        "courier_id": random.choice(COURIERS),
        "duration_minutes": random.randint(15, 120),
        "status": "delivered",
    }