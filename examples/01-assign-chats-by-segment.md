# SPEC 01 — Asignar chats a asesores según el segmento del cliente

> **Estado:** Pendiente  
> **Tipo:** Funcionalidad  
> **Tamaño:** Pequeño  
> **Versión actual:** v1.2.0  
> **Versión objetivo:** v1.3.0  
> **Depende de:** —  
> **Dependencias nuevas:** —  
> **Rama:** —  
> **Creada:** 2026-12-24  
> **Aprobada:** —  
> **Implementada:** —  
> **Objetivo:** Cada chat se asigna al asesor con menos chats abiertos entre los que atienden el segmento del cliente.

---

## Por qué

El CRM abre y cierra chats, pero no dice qué asesor atiende cada uno. `store.advisors` existe y nada lo usa.

---

## Alcance

**Incluye**

- Registrar asesores con nombre y uno o varios segmentos de texto libre.
- Recibir el segmento al abrir un chat.
- Asignar el chat al abrirlo.
- Dejar el chat sin asesor si ningún asesor atiende su segmento.
- Asignar los chats pendientes al registrar un asesor que atiende su segmento.

**No incluye**

- Editar o dar de baja asesores.
- Cambiar el asesor de un chat ya asignado.
- Disponibilidad de asesores (conectado o ausente) y tope de chats por asesor.
- Registro de clientes: quien llama a `openChat` conoce el segmento.
- Lista fija de segmentos o segmento "general".
- Interfaz e integración con WhatsApp.

---

## Contexto del proyecto

- `src/chats.js`: `createStore`, `openChat`, `closeChat`. Todo el cambio de código va aquí.
- `tests/chats.test.js`: `node:test` y `node:assert/strict`. Los tests nuevos van aquí.
- `README.md`: Node 26, sin dependencias, datos en memoria, cada función de `src/` tiene test.
- `npm test` ejecuta `node --test`.

---

## Solución técnica

`addAdvisor(store, name, segments)` (nueva, exportada):

1. Valida los argumentos antes de tocar el store.
2. Guarda `{ id, name, segments }` en `store.advisors`, con `id = store.advisors.length + 1` y una copia de `segments`.
3. Recorre `store.chats` en orden y asigna cada chat con `status: 'open'`, `advisorId: null` y `segment` incluido en los del asesor.
4. Devuelve el asesor.

`openChat(store, phone, segment)`:

1. Crea el chat con `segment: segment ?? null`.
2. Busca los asesores cuyo `segments` incluye el segmento (coincidencia exacta, distingue mayúsculas y espacios).
3. Elige el que tiene menos chats con `status: 'open'`. En empate, el registrado primero.
4. Guarda su `id` en `advisorId`, o `null` si no hay ninguno.

La carga se calcula a partir de `store.chats` en cada asignación. No se guardan contadores.

`closeChat` no cambia: el chat cerrado conserva su `advisorId` y deja de contar como carga.

---

## Datos

```js
// Advisor: { id: number, name: string, segments: string[] }
// Chat:    { id: number, phone: string, segment: string | null, advisorId: number | null, status: 'open' | 'closed' }
```

Los datos viven en memoria. No hay datos existentes que migrar.

---

## Plan de implementación

- [ ] **Step 1: Registrar asesores**
  - Files: `src/chats.js`, `tests/chats.test.js`
  - Do: añadir `addAdvisor` con los puntos 1, 2 y 4 de la solución. Lanza `Error('Name is required')` si `name` no es un string o queda vacío tras `trim()`. Lanza `Error('At least one segment is required')` si `segments` no es un array, está vacío o algún elemento no es un string o queda vacío tras `trim()`. Los valores válidos se guardan sin modificar. Actualizar el comentario de cabecera con la forma de `Advisor`.
  - Check: `npm test`
  - Covers: AC-1, AC-2
  - Commit: `feat: add advisors`

- [ ] **Step 2: Asignar el chat al abrirlo**
  - Files: `src/chats.js`, `tests/chats.test.js`
  - Do: añadir el parámetro `segment` a `openChat` y los campos `segment` y `advisorId` al chat. Poner la elección del asesor en una función interna, no exportada, que `addAdvisor` reutilizará. Actualizar el comentario de cabecera con la forma de `Chat`.
  - Check: `npm test`
  - Covers: AC-3, AC-4, AC-5, AC-6
  - Commit: `feat: assign chats by segment`

- [ ] **Step 3: Asignar pendientes al registrar un asesor**
  - Files: `src/chats.js`, `tests/chats.test.js`
  - Do: añadir a `addAdvisor` el punto 3 de la solución, con la función interna del paso 2.
  - Check: `npm test`
  - Covers: AC-7, AC-8
  - Commit: `feat: assign pending chats to new advisors`

---

## Criterios de aceptación

- [ ] **AC-1** (test): Dado un store vacío, al llamar `addAdvisor(store, 'Ana', ['ventas', 'soporte'])`, `store.advisors` contiene `{ id: 1, name: 'Ana', segments: ['ventas', 'soporte'] }`.
- [ ] **AC-2** (test): Con nombre vacío, lista de segmentos vacía o segmento vacío, `addAdvisor` lanza el error indicado en el paso 1 y `store.advisors` no cambia.
- [ ] **AC-3** (test): Dados un asesor de `ventas` y otro de `soporte`, un chat abierto con `soporte` queda con el `advisorId` del segundo.
- [ ] **AC-4** (test): Dados dos asesores de `ventas`, el primer chat va al primero y el segundo chat al segundo.
- [ ] **AC-5** (test): Dados dos asesores de `ventas` con un chat abierto cada uno, al cerrar el chat del segundo, el siguiente chat de `ventas` va al segundo.
- [ ] **AC-6** (test): Un chat abierto sin segmento, o con un segmento que nadie atiende, queda `open` con `advisorId: null`.
- [ ] **AC-7** (test): Dados dos chats pendientes de `ventas`, al registrar un asesor de `ventas`, ambos quedan asignados a él.
- [ ] **AC-8** (test): Al registrar un asesor, no cambian los chats cerrados, los de otro segmento ni los ya asignados.

---

## Casos límite y errores

| Caso | Resultado esperado |
| --- | --- |
| `openChat` sin segmento | `segment: null`, `advisorId: null` |
| `Ventas` frente a `ventas` | Segmentos distintos |
| Se cierra un chat pendiente | Queda `closed` con `advisorId: null` y nunca se asigna |
| Segmento repetido en un asesor | Se guarda tal cual y no altera la asignación |
| Dos asesores con el mismo nombre | Permitido, se distinguen por `id` |
| El primer asesor de un segmento recibe muchos pendientes | Los recibe todos, no hay tope |

---

## Decisiones

- **Elegido:** el segmento llega como argumento de `openChat`. **Descartado:** registro de clientes y selección posterior por el cliente.
- **Elegido:** menos chats abiertos, empate por orden de registro. **Descartado:** round-robin y tope por asesor.
- **Elegido:** sin asesor, el chat se abre pendiente. **Descartado:** segmento "general" y rechazar el chat.
- **Elegido:** segmentos de texto libre y asignación de pendientes al registrar asesores. **Descartado:** lista fija de segmentos.
- **Decidido al redactar:** validaciones de `addAdvisor`, coincidencia exacta de segmentos y todo el código en `src/chats.js`.

---

## Riesgos

| Riesgo | Mitigación |
| --- | --- |
| Un error de escritura en un segmento deja chats pendientes sin aviso | Ninguna en esta spec. Se ven por `advisorId: null` |

---

## Reglas de commit

- Un commit por paso, solo cuando su check pasa. El siguiente paso no empieza antes.
- Conventional Commits, como `feat: add chats`.
- Mensajes limpios sobre el cambio. Sin coautores, sin "Generated with" y sin nombres de herramientas o modelos de IA en commits, ramas o pull requests.

---

## Historial

- 2026-12-24: creada.
