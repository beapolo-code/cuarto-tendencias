.PHONY: deploy pull logs status down

deploy:
	docker stack deploy -c stack.yml quinto

pull:
	docker pull ghcr.io/byronmoreno/landing:1.0.0

logs:
	docker service logs -f quinto_web

status:
	docker stack ps quinto

down:
	docker stack rm quinto
