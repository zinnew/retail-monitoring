up: 
	docker compose up -docker

down: 
	docker compose down

logs: 
	docker compose logs -f

simulate: 
	cd simulator && python main.py

bulk: 
	cd simulator && python bulk_generate.py

count: 
	curl http://localhost:9200/retail-events/_count

clean: 
	docker compose down -v