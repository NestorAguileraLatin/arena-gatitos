---
name: arena-gatitos-web
description: Reglas y decisiones de la tienda online de Arena de gatitos: estilo Bento Grid + 3D Tilt, estructura, carrito con escala de precios, pedido por WhatsApp, rapidez, seguridad y pruebas. Úsalo para crear, cambiar o revisar la página web del negocio.
---

# Tienda online de Arena de gatitos

## Objetivo
Una tienda rápida, para celular primero, donde el cliente arma su pedido y lo envía por WhatsApp. Sin pagos en línea: se paga al recibir.

## Skills que se usan juntos
- frontend-design (Anthropic): cómo diseñar bien.
- arena-gatitos-precios: precios, escala y entrega. Ningún precio se escribe a mano fuera de ahí.
- arena-gatitos-marca: logo, colores, tipografía y tono.

## Estilo elegido: Bento Grid + 3D Tilt (opción B)
- Bloques de distintos tamaños con CSS Grid: 4 columnas en computador, 2 en tablet y 1 en celular.
- Tarjetas que se inclinan hacia el mouse (máximo 8 a 10 grados), con brillo y sombra que se mueven. En celular se inclinan al tocar.
- Los bloques entran con un giro suave al bajar por la página.
- Sin Three.js ni librerías pesadas: solo CSS y JavaScript propio.
- Con "reducir movimiento" activado, se apagan el tilt y las animaciones.

## Orden de los bloques (celular)
1. Portada: logo, saco ilustrado, "Envío gratis en ruta", comunas, "Pagas al recibir" y botón "Ver precios".
2. Pago al recibir + Delivery express 6 h (lado a lado).
3. "Llevando 2 ahorras".
4. Easy Clean 20 kg, con contador por aroma.
5. Turbo Clean 5 x 4 kg, con selector de 5 aromas.
6. Ruta (3 comunas) + Retiro en La Cruz (lado a lado).
7. Negocios: "Trato preferencial, entrega en ruta y precio según volumen" + botón Cotizar.
8. Cómo funciona: eliges, envías por WhatsApp, recibes y pagas.
9. Cierre con los gatitos y botón "Hacer mi pedido por WhatsApp".
10. Preguntas frecuentes y pie de página con redes.
- Barra de carrito siempre fija abajo en celular.

## Archivos (carpeta web/ del repositorio)
- index.html: estructura y textos.
- estilos.css: colores, grilla y efectos.
- tienda.js: carrito y envío a WhatsApp.
- precios.js: TODOS los precios en un solo lugar (solo precios de venta, nunca costos).
- img/: logo y fotos en WebP comprimido.

## Stock por aroma
- Cada aroma tiene un interruptor de disponible o agotado en precios.js.
- Easy Clean: un contador por aroma, con los mismos 5 aromas que Turbo Clean. Hoy solo lavanda está disponible; café, manzana, talco de bebé y limón se muestran como "Agotado" hasta que llegue stock.
- Turbo Clean: un contador por cada aroma (lavanda, café, manzana, talco de bebé y limón).
- Un aroma agotado se muestra en gris con la etiqueta "Agotado" y no se puede agregar. Si estaba en un pedido guardado, se quita.
- Cuando el dueño avisa que se acabó o llegó un aroma, se cambia su interruptor.

## Carrito
- Lo que el cliente marca en los contadores entra al tiro al pedido; no hay botón "agregar".
- Todos los contadores parten en 0.
- El tramo de precio se calcula con el total de unidades mezcladas (1, 2 a 4, desde 5).
- Muestra el ahorro en vivo.
- Opciones de entrega:
  1. Envío gratis en ruta (te confirmamos el día por WhatsApp).
  2. Delivery express en 6 horas: +$5.000.
  3. Retiro en La Cruz, coordinando por WhatsApp.
- Campos obligatorios: nombre, comuna (lista de 3) y dirección. La dirección no se pide si es retiro.
- Guarda solo productos y cantidades en el navegador, nunca datos personales.

## Mensaje que llega por WhatsApp (+56 9 6435 1217)
```
Hola, quiero hacer este pedido:
• 2 Turbo Clean, aroma Lavanda: $30.000
• 1 Easy Clean, Lavanda: $16.500
Total: $46.500 (3 unidades, precio de 2 a 4)
Entrega: Envío gratis en ruta
Nombre: …
Comuna: …
Dirección: …
```

## Rapidez
- Menos de 150 KB sin fotos y menos de 400 KB con fotos.
- Ilustraciones en SVG, fotos en WebP que cargan al llegar a ellas, una sola tipografía.
- Meta: 90 o más en Google PageSpeed para celular.
- Debe funcionar en Android, iPhone y computador, en Chrome, Safari, Samsung Internet y en el navegador interno de Facebook e Instagram, incluidos celulares básicos.

## Seguridad
- Sin servidor, sin base de datos y sin pagos en línea.
- Todo lo que escribe el cliente se trata como texto, nunca como código.
- Política de seguridad de contenido: sin programas de terceros, salvo la tipografía.
- HTTPS obligatorio.
- Nada de costos, márgenes ni datos de clientes en la carpeta web/.
- Sin Pixel de Meta ni seguimiento sin aprobación previa del dueño.

## Pruebas antes de publicar
1. Precios de todos los casos: 1 unidad, 2 mezcladas, 5 mezcladas, con express y retiro.
2. Que el mensaje de WhatsApp salga completo.
3. Que no se pueda meter código en los campos.
4. Tamaños de 360, 390, 768 y 1280 px.
5. Velocidad con PageSpeed.

## Publicación
1. Vista previa en un link para que el dueño la pruebe.
2. Guardar en GitHub (NestorAguileraLatin/arena-gatitos, carpeta web/).
3. Publicar con Cloudflare Pages o Netlify desde el repositorio privado.
4. Dominio propio al final.

## Regla de trabajo
Antes de crear o cambiar la página, mostrar el plan al dueño y esperar su visto bueno.
