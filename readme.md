# Sistema distribuido de pedidos

## requisitos

usamos docker desktop, docker compose, terminal usando curl

## Ejecucion

En la terminal de vscode ejecutamos el comando 
"docker compose up --build -d"

## verificamos servicios

en la terminal verificamos con "docker compose ps"







## Prueba

curl "http://localhost:8080/pedido?cantidad=3&precio=4"

Resultado esperado 12.0

## Prueba con otros valores

curl "http://localhost:8080/pedido?cantidad=5&precio=10"

Resultado esperado 50.0

## haremos el recorrido de la solicitud
el cliente envia la cantidad y el precio al servicio que definimos como entrada mediante el puerto asignado 8080.

1. entrada envia una solicitud por el protocolo http al servidor procesador utilizando http://procesador:5000/calcular

2. el procesador multiplica la cantidad por el precio y devuelve el subtoral en formato json.

3. Entrada devielve el resultado al cliente

entrada publica un puerto al computador.

## Problema con localhost
cada contenedor tiene su proprio entorno
si entra utiliza localhost, e intenta contarse a si mismo y no con el contenedor prosesador

la solucion que puedo yo utilizar es el nombre del servicio de docker compose y  su puerto interno que lo definimos como procesador:5000

Docker compose podria resolver ese nombre mediante su dns interno.




## para detener los servicios

docker compose down


