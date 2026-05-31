# Retail System Monitoring Dashboard

A real-time monitoring dashboard for a simiulated supermarket systen, built with Python, Elasticsearch, and Kibana, containerized with Docker. 

## What it does 

Simulate a live retail system generating thousands of events across four categories: 
- **Orders** : products, quantities, prices, customers
- **Payments** : methods, amounts, success/failure rates
- **Inventory** : stock levels, warehouse locations, low-stoc alerts
- **Deliveries** : couriers, durations, completion status

All events are ingested into Elasticsearch and visualized in real-time Kibana dashboards. 

## Dashboards

| Panel | Description |
|---|---|
| Sales per hour | Order volume over time |
| Failed transactions | Count of failed payments |
| Inventory alerts | Products woth low stock |
| Average processing time | Mean payments latency in ms |
| Event throughput | All event types per minute |

## Tech stack 

- **Python** : event simulation and Elasticsearch ingestion 
- **Elasticsearch** : event storage and indexing 
- **Kibana** : real-time dashboards 
- **Docker** _ containerized setip, one command to run