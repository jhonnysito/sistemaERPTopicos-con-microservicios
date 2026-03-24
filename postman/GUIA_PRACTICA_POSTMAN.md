# Guia practica de Postman para este proyecto

## Objetivo
Practicar pruebas de API para los modulos de inventario, compra y venta usando Postman.

Esta guia te ayuda a:
- importar coleccion y environments
- ejecutar flujo completo
- validar respuestas y stock
- repetir pruebas con diferentes datos

## Archivos que ya tienes
- Coleccion principal: [postman/erp-modulos-inventario-compra-venta.postman_collection.json](postman/erp-modulos-inventario-compra-venta.postman_collection.json)
- Environment local: [postman/erp-local.postman_environment.json](postman/erp-local.postman_environment.json)
- Environment staging: [postman/erp-staging.postman_environment.json](postman/erp-staging.postman_environment.json)

## Requisitos previos
1. Tener el backend encendido en local.
2. Tener Postman abierto.
3. Tener seleccionada la URL correcta en el environment.

Para local:
- baseUrl = http://127.0.0.1:8000
- tenantId = 1 (o el tenant que quieras probar)

## Paso 1: levantar el backend
En terminal del proyecto ejecuta:

```powershell
Set-Location "d:/Universidad/Topicos/serverlessV/sistemaERPTopicos-con-microservicios"
d:/Universidad/Topicos/serverlessV/.venv/Scripts/python.exe manage.py runserver 127.0.0.1:8000
```

Si todo va bien, veras algo como:
- Starting development server at http://127.0.0.1:8000/

## Paso 2: importar en Postman
1. Click en Import.
2. Importa la coleccion:
   - erp-modulos-inventario-compra-venta.postman_collection.json
3. Importa el environment que usaras:
   - ERP Local o ERP Staging
4. Selecciona el environment activo en la esquina superior derecha.

## Paso 3: ejecutar flujo completo (orden recomendado)
Ejecuta las requests en este orden:

1. 1 - Crear Cliente
2. 2 - Crear Producto
3. 3 - Crear Compra
4. 4 - Verificar Stock Post Compra
5. 5 - Crear Venta
6. 6 - Verificar Stock Post Venta

## Validaciones esperadas
- Crear Cliente: status 201
- Crear Producto: status 201
- Crear Compra: status 201
- Verificar Stock Post Compra: status 200 y stock_actual = stockInicial + 2
- Crear Venta: status 201
- Verificar Stock Post Venta: status 200 y stock_actual = stockDespuesCompra - 1

## Que variables se guardan automaticamente
La coleccion usa variables para no escribir IDs a mano.

Se guardan automaticamente:
- clienteId
- productoId
- stockAntesCompra
- stockDespuesCompra

Puedes verlas en:
- Collection Variables de la coleccion

## Practicas sugeridas
### Practica A: compra y venta basicas
- Ejecuta el flujo completo 3 veces.
- Verifica que siempre termine sin errores.

### Practica B: cambiar cantidades
Edita temporalmente en la request de compra y venta:
- compra cantidad = 5
- venta cantidad = 2

Verifica que:
- stock final = stock inicial + 5 - 2

### Practica C: validar errores controlados
1. En venta, pon cliente invalido (por ejemplo 999999).
2. Ejecuta la request de venta.
3. Confirma que devuelve 400 y mensaje util.

### Practica D: probar con otro tenant
1. Cambia tenantId en el environment.
2. Repite flujo completo.
3. Verifica que los datos se crean bajo ese tenant.

## Troubleshooting rapido
### Error 404
- Revisa baseUrl.
- Revisa que el backend este levantado.

### Error 400 en cliente por ci
- El campo ci tiene maximo 15 caracteres.

### Error de conexion
- Verifica puerto y host.
- Confirma que runserver sigue corriendo.

### Variables vacias
- Ejecuta primero Crear Cliente y Crear Producto.
- Revisa Collection Variables.

## Modo staging
Para usar staging:
1. Selecciona ERP Staging.
2. Ajusta baseUrl con tu dominio real de staging.
3. Ajusta tenantId segun tu ambiente.
4. Ejecuta la misma coleccion.

## Checklist final por sesion
- Backend encendido
- Environment correcto seleccionado
- baseUrl correcto
- tenantId correcto
- Flujo 1 a 6 ejecutado
- Status esperados verificados
- Stock validado

## Consejo
Cuando termines una practica, exporta el reporte del Runner de Postman y guardalo junto a tus evidencias.
