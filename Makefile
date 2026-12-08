deploy:
	docker stack deploy -c stack.yml quinto

pull:
	docker pull ghcr.io/beapolo-code/cuarto-tendencias:1.0.0

logs:
	docker service logs -f quinto_web

status:
	docker stack ps quinto

down:
	docker stack rm quinto