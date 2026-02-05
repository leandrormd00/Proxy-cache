# Práctica 10 – Proxy inverso y caché

## Descripción
En esta práctica se despliega una infraestructura de microservicios utilizando Docker Compose,
implementando un proxy inverso con NGINX y un sistema de caché multinivel para mejorar el
rendimiento y la seguridad.

La arquitectura está compuesta por:
- NGINX como proxy inverso y caché HTTP (nivel 1).
- API backend desarrollada en Python con Flask.
- Redis como base de datos en memoria y caché persistente (nivel 2).

---

## Arquitectura
La infraestructura sigue el siguiente flujo:

Cliente → NGINX (Puerto 80) → API Flask → Redis

NGINX es el único punto de entrada expuesto, mientras que la API y Redis permanecen aislados
en una red privada interna.

*(Se adjunta diagrama de la arquitectura en la documentación)*

---

## Instrucciones de despliegue

Clonar el repositorio:
```bash
git clone https://github.com/USUARIO/practica-proxy-cache.git
cd practica-proxy-cache
