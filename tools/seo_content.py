"""Copy for the long-form SEO pages (services, prices, articles). Rendered by seo_guides.py.

Rules (SEBAS-BREGNI-PROYECTO.md): never invent clients, figures, years or testimonials.
No prices are published: everything is quoted per project. Quotes are the brand's own lines
or pull quotes from the text, never testimonials. Brands seen in photos are projects, not clients.
Numbering in comments = number in SEO-KEYWORDS.md, section 10.
"""

D = "2026-12-01"
PROD = ("Fotografía de producto", "/fotografia-de-producto/")
JOY = ("Fotografía de joyería y relojes", "/fotografia-de-joyeria-y-relojes/")
FOOD = ("Fotografía de comida", "/fotografia-de-comida/")
MODA = ("Fotografía de moda", "/fotografia-de-moda/")
PETS = ("Fotografía de mascotas", "/fotografia-de-mascotas/")
MOTO = ("Fotografía de motos", "/fotografia-de-motos/")
VID = ("Video comercial", "/video-comercial/")

GUIDES = [

# 1 ---------------------------------------------------------------------------
dict(path="/precios/", kind="service", priority="0.9", date=D,
 rooms=["objects", "jewelry", "food", "people"],
 kicker="Precios · Guatemala", serviceType="Fotografía comercial y de producto",
 h1="Precios de fotografía en Guatemala",
 title="Precios de fotografía profesional en Guatemala | Sebas Bregni Photography",
 desc="Cuánto cobra un fotógrafo profesional en Guatemala: de qué depende el precio de una sesión, qué incluye y cómo se cotiza cada proyecto.",
 lead="De qué depende lo que cobro, sin letra pequeña. Cada sesión se cotiza según el proyecto: cuántas fotos, cuántos productos y qué producción lleva.",
 hero="mg-1991", hero_btn="Cotizar mi sesión",
 aside="Sesión de producto en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="paquetes", h="Sesión de producto en estudio", toc="Sesión en estudio", blocks=[
   ("p", "Casi todas las preguntas que me llegan empiezan igual: <strong>¿cuánto cobras?</strong> No publico precios porque cada proyecto es distinto, pero sí te explico de qué depende. En producto en estudio, lo que mueve la cotización es esto:"),
   ("prices",),
   ("p", "Mientras más fotos pides en la misma sesión, menos cuesta cada una, porque la luz y el set se arman una sola vez. Si vas a lanzar varios productos o a llenar una tienda en línea, conviene juntarlos en una sesión."),
   ("quote", "Pagas por fotos terminadas, no por horas en el estudio."),
  ]),
  dict(id="incluye", h="Qué incluye cada sesión", blocks=[
   ("list", ["<strong>Producto en estudio</strong>, con luz armada para tu producto: reflejos controlados, textura y color fiel.",
             "<strong>Producto con mascota</strong>, si tu marca lo necesita. Es algo que casi ningún estudio ofrece y aquí va incluido. <a href=\"/fotografia-de-producto/con-mascotas/\">Cómo funciona</a>.",
             "<strong>Retoque de color</strong> en cada foto entregada.",
             "<strong>Cinco fondos</strong> para elegir: blanco, rojo, rosado, verde y celeste.",
             "<strong>Entrega por Google Drive</strong> en JPG de alta resolución."]),
   ("img", "g0a3428", "Fotografía de producto en estudio, fondo blanco."),
  ]),
  dict(id="condiciones", h="Condiciones claras", blocks=[
   ("facts", [("50%", "de anticipo para reservar la fecha"), ("2", "rondas de cambios incluidas"), ("JPG", "en alta resolución, sin archivos RAW")]),
   ("p", "El anticipo aparta tu fecha en el calendario del estudio. Las dos rondas de cambios sirven para ajustar color, encuadre o elegir otra toma de la sesión. Si después hacen falta más, cada ronda extra se cotiza aparte."),
   ("p", "La cotización indica siempre si el monto lleva IVA, para que no haya sorpresas al pagar."),
   ("cta", "¿Ya sabes cuántas fotos necesitas?", "Escríbeme el producto, el número de fotos y la fecha que tienes en mente. Te confirmo disponibilidad y te mando la cotización.", "Reservar mi sesión"),
  ]),
  dict(id="a-medida", h="Lo que se cotiza a medida", toc="Proyectos a medida", blocks=[
   ("p", "Hay trabajos que salen del estudio o suman producción: una campaña con modelos, un restaurante que necesita su menú completo, fotos en locación, una moto en estudio o video para redes. En esos casos el precio depende de cuatro cosas:"),
   ("steps", [("Cuántas fotos o piezas finales", "Es lo primero que te voy a preguntar, igual que en el formulario de cotización."),
              ("Dónde se hace", "En el estudio o en tu local, tu hotel o tu restaurante. Salir del estudio implica traslado y montaje de luz."),
              ("Quién más participa", "Modelos, maquillaje, estilismo o food styling cambian el presupuesto."),
              ("Si lleva video", "Un reel o un film se cotiza aparte de las fotos.")]),
   ("pair", "g0a7916", "g0a5085", "Comida en locación y moda con modelo: dos trabajos que se cotizan a medida."),
   ("p", "Para comida y restaurantes lo explico con detalle en <a href=\"/fotografia-para-restaurantes/\">fotografía para restaurantes</a>; para ropa y accesorios, en <a href=\"/fotografia-para-marcas-de-ropa/\">fotografía para marcas de ropa</a>."),
  ]),
  dict(id="como-reservar", h="Cómo reservar", blocks=[
   ("steps", [("Me escribes", "Por el <a href=\"/#contact\">formulario de cotización</a> o por Instagram: producto, cantidad de fotos y fecha."),
              ("Te mando la cotización", "Con el número de fotos, el fondo y lo que incluye. Sin sorpresas después."),
              ("Apartas con el 50%", "Y la fecha queda tuya."),
              ("Sesión y entrega", "Fotografío, retoco el color y te entrego por Google Drive.")]),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuánto cobra un fotógrafo profesional en Guatemala?", "Depende del tipo de trabajo. En mi estudio, cada sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son. Campañas, locaciones y video se cotizan a medida."),
  ("¿Cuánto cuesta una sesión fotográfica profesional?", "Una sesión de producto en estudio se cotiza según el proyecto. Incluye retoque de color y entrega por Google Drive."),
  ("¿Cobras por hora?", "No. Cobro por fotos finales entregadas, así sabes desde el inicio cuánto vas a pagar."),
  ("¿La cotización incluye IVA?", "La cotización lo indica siempre por escrito, para que sepas el total antes de reservar."),
  ("¿Entregas los archivos RAW?", "No. Se entregan JPG de alta resolución con el color ya trabajado."),
  ("¿Cómo se reserva una fecha?", "Con el 50% de anticipo."),
 ],
 related=["/fotografia-de-producto/precios/", "/articulos/cuanto-cuesta-un-fotografo-en-guatemala/", "/fotografia-de-producto/con-mascotas/"],
 cats=[PROD, JOY, FOOD, MODA, VID],
 end=("Una cotización clara, en un mensaje.", "Dime qué producto tienes y cuántas fotos necesitas. Te respondo con la cotización, el fondo y la fecha."),
),

# 2 ---------------------------------------------------------------------------
dict(path="/fotografia-de-producto/precios/", kind="service", priority="0.9", date=D, parent=PROD,
 rooms=["objects", "jewelry", "animals"],
 kicker="Fotografía de producto · Precios", serviceType="Fotografía de producto",
 h1="Fotografía de producto: precios",
 title="Fotografía de producto, precio en Guatemala y de qué depende | Sebas Bregni",
 desc="¿Cuánto cuesta una foto de producto? De qué depende el precio de una sesión en estudio en Guatemala, qué incluye y cómo pedir tu cotización.",
 lead="De qué depende el precio de una foto de producto en mi estudio, qué incluye la sesión y cómo saber cuántas fotos necesitas.",
 hero="coke-red", hero_btn="Cotizar fotos de producto",
 aside="Sesión de producto en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="paquetes", h="De qué depende el precio", toc="De qué depende", blocks=[
   ("p", "La pregunta exacta que más se busca es <em>¿cuánto se cobra por fotografía de producto?</em> No publico precios: cada sesión se cotiza según el proyecto. Esto es lo que la define:"),
   ("prices",),
   ("p", "No cobro por hora. La cotización es por <strong>fotos finales</strong>: las que eliges, ya con el color trabajado, listas para tu tienda, tu catálogo o tus redes."),
  ]),
  dict(id="por-foto", h="Por qué conviene juntar fotos", toc="Juntar fotos", blocks=[
      ("p", "Mientras más fotos haces en una misma sesión, menos cuesta cada una. Si tienes una línea de productos, variantes de color o vas a publicar seguido, conviene hacerlas en una sola sesión. Si es un solo producto para un lanzamiento, con pocas fotos alcanza."),
   ("quote", "Una buena foto de producto se paga una vez y trabaja todos los días en tu tienda."),
  ]),
  dict(id="elegir", h="Cuántas fotos necesitas", blocks=[
   ("list", ["<strong>5 fotos</strong>: un producto, un lanzamiento, una pieza para anuncio y algunas tomas de detalle.",
             "<strong>10 fotos</strong>: dos o tres productos, o uno solo con fondo blanco, fondo de color y detalle.",
             "<strong>15 fotos</strong>: una colección corta, una tienda en línea que empieza o el contenido de un mes."]),
   ("pair", "mg-1864", "mg-1965", "Mismo producto, distinto fondo de color: cada versión cuenta como una foto final."),
   ("cta", "¿No sabes cuál te conviene?", "Mándame foto de tus productos con el celular y te digo cuántas tomas necesitas, sin compromiso.", "Pedir recomendación"),
  ]),
  dict(id="incluye", h="Qué incluye y qué no", blocks=[
   ("p", "<strong>Incluye:</strong> producto en estudio, producto con mascota, retoque de color, manejo básico de la mascota y entrega por Google Drive. Puedes elegir entre cinco fondos: blanco, rojo, rosado, verde y celeste."),
   ("p", "<strong>No incluye:</strong> archivos RAW, rondas de cambios después de la segunda (se cotizan aparte) ni producción fuera del estudio. Si necesitas modelo, locación o video, se arma una <a href=\"/precios/\">cotización a medida</a>."),
   ("img", "g0a8317", "Producto con mascota en estudio: arnés y correa sobre fondo beige."),
  ]),
  dict(id="pago", h="Pago y entrega", blocks=[
   ("steps", [("Anticipo del 50%", "Aparta la fecha de la sesión."),
              ("Sesión en estudio", "Traes tus productos y, si aplica, a la mascota."),
              ("Selección y retoque", "Eliges las fotos y retoco el color de cada una."),
              ("Entrega por Google Drive", "JPG en alta resolución. Dos rondas de cambios incluidas.")]),
  ]),
 ],
 faq=[
  ("¿Cuánto cuesta una fotografía de producto?", "Depende de cuántas fotos finales necesitas, cuántos productos son y qué tan difícil es la superficie. Se cotiza según el proyecto; mientras más fotos en una sesión, menos cuesta cada una."),
  ("¿Cuánto se cobra por fotografía de producto en Guatemala?", "En mi estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son, con retoque de color y entrega por Google Drive."),
  ("¿Y si necesito muchas fotos?", "Se cotiza según la cantidad y el tipo de producto. Escríbeme cuántas necesitas y te mando la cotización."),
  ("¿Cada fondo de color cuenta como otra foto?", "Cada foto final entregada cuenta como una, sin importar el fondo. Puedes combinar fondos en la misma sesión."),
  ("¿Puedo pedir cambios?", "Sí. Hay dos rondas de cambios incluidas; desde la tercera, cada ronda se cotiza aparte."),
 ],
 related=["/precios/", "/fotografia-para-ecommerce/", "/articulos/como-elegir-fotografo-de-producto/"],
 cats=[PROD, JOY, PETS],
 end=("Tus productos, con la luz que merecen.", "Dime cuántas fotos necesitas. Te mando la cotización, la fecha y el fondo en un mensaje."),
),

# 3 ---------------------------------------------------------------------------
dict(path="/fotografia-publicitaria/", kind="service", priority="0.9", date=D,
 rooms=["objects", "jewelry", "motion", "people", "moving-image"],
 kicker="Servicio · Fotografía comercial", serviceType="Fotografía publicitaria",
 h1="Fotografía publicitaria en Guatemala",
 title="Fotografía publicitaria y comercial en Guatemala | Sebas Bregni Photography",
 desc="Fotografía publicitaria y comercial para marcas y agencias en Guatemala: producto, joyería, moda, comida, motos y video, en estudio o en locación.",
 lead="Fotos que venden algo. Producto, joyería, moda, comida y motos para marcas y agencias, en estudio o en locación, y el video cuando la campaña lo pide.",
 hero="g0a7646", hero_btn="Cotizar una campaña",
 aside="Campañas para marcas y agencias. Producto en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="que-es", h="Una foto con un trabajo que hacer", toc="Qué es", blocks=[
   ("p", "La fotografía publicitaria no es la foto más bonita: es la que hace que alguien se detenga, entienda el producto y quiera tenerlo. Por eso cada sesión empieza con una pregunta sencilla: <strong>¿dónde va a vivir esta foto?</strong> Un anuncio vertical, una valla, una ficha de e-commerce y un catálogo impreso piden luces y encuadres distintos."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
   ("p", "Trabajo para marcas y para agencias. A veces llego con el concepto; otras, la agencia trae el arte y mi trabajo es que la luz lo haga posible."),
  ]),
  dict(id="sectores", h="Lo que fotografío", blocks=[
   ("list", ["<a href=\"/fotografia-de-producto/\">Producto y bodegón</a>: latas, dispositivos, objetos, still life.",
             "<a href=\"/fotografia-de-joyeria-y-relojes/\">Joyería y relojes</a>: macro, reflejo y detalle.",
             "<a href=\"/fotografia-para-marcas-de-ropa/\">Moda y accesorios</a>, con modelos en estudio.",
             "<a href=\"/fotografia-para-restaurantes/\">Comida y restaurantes</a>, en locación.",
             "<a href=\"/fotografia-de-motos/\">Motos</a> iluminadas como escultura.",
             "<a href=\"/video-comercial/\">Video comercial</a> y reels para la misma campaña."]),
   ("pair", "triumph-34", "citizen-1", "Una motocicleta y un reloj: la misma idea de luz aplicada a dos escalas."),
  ]),
  dict(id="luz", h="La luz es la idea", blocks=[
   ("p", "En publicidad, la luz decide el tono antes que cualquier texto. Una luz dura y lateral hace que un metal se vea preciso; una luz amplia y suave vuelve amable una piel o una tela. En una lata fría, el reflejo largo y las gotas cuentan que está helada sin escribirlo."),
   ("img", "g0a3455", "La luz cuenta la temperatura: gotas y reflejo en una lata."),
   ("quote", "Si tienes que explicar la foto, la luz no hizo su trabajo."),
   ("cta", "¿Tienes una campaña en camino?", "Cuéntame el producto, el formato y la fecha de salida. Armo la propuesta de luz y el presupuesto.", "Hablar de mi campaña"),
  ]),
  dict(id="estudio-o-locacion", h="Estudio o locación", blocks=[
   ("p", "El estudio da control total: cinco fondos (blanco, rojo, rosado, verde y celeste), luz repetible y la posibilidad de que una serie entera se vea igual. La locación da contexto: el comedor de un restaurante, la terraza de un hotel, la calle. Muchas campañas usan las dos."),
   ("pair", "mg-1965", "mg-1381", "Estudio con fondo de color y locación frente al lago de Atitlán."),
  ]),
  dict(id="proceso", h="Cómo trabajamos", blocks=[
   ("steps", [("Brief", "Qué se vende, a quién y en qué formatos va a salir."),
              ("Propuesta y cotización", "Número de fotos, fondos o locación, y si hay modelo o video."),
              ("Sesión", "En estudio o en locación, con la luz armada para cada toma."),
              ("Entrega", "JPG en alta resolución con el color trabajado, por Google Drive.")]),
   ("p", "Los precios de producto en estudio están publicados en <a href=\"/precios/\">precios</a>. Las campañas con modelo, locación o video se cotizan a medida."),
  ]),
 ],
 faq=[
  ("¿Qué es la fotografía publicitaria?", "Es la fotografía hecha para vender un producto o una marca: anuncios, catálogos, e-commerce, empaques y redes. Se planifica según el formato donde va a salir."),
  ("¿Trabajas con agencias de publicidad?", "Sí. Trabajo para marcas directas y para agencias, siguiendo su arte o proponiendo la luz desde cero."),
  ("¿Cuánto cuesta una sesión de fotografía publicitaria?", "Producto en estudio se cotiza según el proyecto. Campañas con modelo, locación o video se cotizan a medida."),
  ("¿También haces video?", "Sí, video comercial y reels, solos o junto a la sesión de fotos."),
 ],
 related=["/fotografia-para-ecommerce/", "/fotografia-para-marcas-de-ropa/", "/articulos/que-es-la-fotografia-de-producto/"],
 cats=[PROD, JOY, MODA, FOOD, MOTO, VID],
 end=("Tu próxima campaña empieza con la luz.", "Mándame el brief, aunque sea corto. Te respondo con una propuesta y un número."),
),

# 4 ---------------------------------------------------------------------------
dict(path="/fotografia-para-ecommerce/", kind="service", date=D,
 rooms=["objects", "jewelry", "people"],
 kicker="Servicio · Tiendas en línea", serviceType="Fotografía para e-commerce",
 h1="Fotografía para e-commerce",
 title="Fotografía para e-commerce y tiendas en línea en Guatemala | Sebas Bregni",
 desc="Fotos de producto para tienda en línea en Guatemala: fondo blanco, color y detalle, consistentes en todo el catálogo. Cotización según tu proyecto.",
 lead="En una tienda en línea nadie puede tocar el producto. La foto tiene que hacerlo por ellos: mostrar el tamaño, la textura y el color real, y verse igual de una ficha a la otra.",
 hero="g0a3428", hero_btn="Cotizar fotos para mi tienda",
 aside="Fotos para tu tienda, con cotización según tu catálogo.",
 sections=[
  dict(id="por-que", h="La foto es el vendedor", toc="Por qué importa", blocks=[
   ("p", "En una tienda física el cliente levanta el producto, lo gira y lo mira a la luz. En línea solo tiene tus fotos. Si el color no es real, te lo devuelven; si la foto se ve oscura o torcida, ni siquiera llega al carrito."),
   ("quote", "En línea, el cliente no compra el producto. Compra la foto del producto."),
  ]),
  dict(id="tomas", h="Las tomas que necesita cada producto", toc="Tomas que necesitas", blocks=[
   ("steps", [("Principal sobre fondo limpio", "La foto de la ficha y de los listados: producto completo, centrado, fondo blanco o de color."),
              ("Ángulos", "Frente, perfil, posterior. Lo que el cliente haría con las manos."),
              ("Detalle", "Textura, costura, acabado, cierre. Aquí se ve la calidad."),
              ("Escala o uso", "En la mano, puesto o con una mascota, para que se entienda el tamaño.")]),
   ("pair", "g0a4974", "g0a3474", "Escala en la mano y detalle en el estuche."),
  ]),
  dict(id="consistencia", h="Que todo el catálogo se vea igual", toc="Consistencia", blocks=[
   ("p", "Lo que más delata una tienda armada a la carrera es que cada foto parece de un día distinto. En estudio la luz queda fija: mismo ángulo, misma distancia, mismo blanco. Así, cuando agregues productos el próximo mes, la tienda sigue viéndose como una sola marca."),
   ("p", "Además del blanco, el estudio tiene fondos rojo, rosado, verde y celeste. Un color propio en las fotos de campaña ayuda a que tu marca se reconozca en redes sin leer el nombre."),
   ("img", "mg-1991", "Fondo de color para fotos de campaña y redes."),
   ("cta", "¿Vas a abrir o renovar tu tienda?", "Dime cuántos productos tienes y en qué plataforma vendes. Te recomiendo el paquete y las tomas.", "Cotizar mi catálogo"),
  ]),
  dict(id="precio", h="Precio", blocks=[
   ("prices",),
   ("p", "Para tiendas conviene juntar varios productos en una sola sesión: mientras más fotos, menos cuesta cada una. Si tu catálogo es grande, lo cotizamos por volumen. Detalle completo en <a href=\"/fotografia-de-producto/precios/\">precios de fotografía de producto</a>."),
  ]),
  dict(id="entrega", h="Entrega lista para subir", blocks=[
   ("p", "Entrego JPG en alta resolución por Google Drive, con el color trabajado. Desde ahí puedes exportar el tamaño que pida tu plataforma. Hay dos rondas de cambios incluidas por si hace falta ajustar algo."),
  ]),
 ],
 faq=[
  ("¿Qué fotos necesita una tienda en línea?", "Como mínimo, una principal sobre fondo limpio, dos o tres ángulos y un detalle por producto. Si el tamaño no es obvio, una foto de escala o en uso."),
  ("¿Fondo blanco o fondo de color?", "Blanco para las fichas y los marketplaces; color para campañas, portadas y redes. En el estudio hay blanco, rojo, rosado, verde y celeste."),
  ("¿Cuánto cuestan las fotos para tienda online?", "Se cotiza según el número de fotos finales y de productos. Catálogos más grandes se cotizan por volumen."),
 ],
 related=["/fotografia-de-producto/precios/", "/articulos/que-es-la-fotografia-de-producto/", "/fotografia-para-marcas-de-ropa/"],
 cats=[PROD, JOY, MODA],
 end=("Que tu tienda se vea como tu marca.", "Cuéntame cuántos productos tienes y te digo cuántas fotos necesitas."),
),

# 5 ---------------------------------------------------------------------------
dict(path="/fotografia-de-producto/con-mascotas/", kind="service", date=D, parent=PROD,
 rooms=["animals", "objects"],
 kicker="Servicio · Marcas pet", serviceType="Fotografía de producto con mascotas", offers=True,
 h1="Fotografía de producto con mascotas",
 title="Fotografía de producto con mascotas en Guatemala | Sebas Bregni Photography",
 desc="Fotos de producto con perros y gatos en estudio en Guatemala para marcas pet: collares, arneses, juguetes, camas y alimento. Incluido en la sesión de producto, con cotización según tu proyecto.",
 lead="Un arnés sobre una mesa es un objeto. Puesto en un perro que mira hacia arriba, es una promesa. Fotografío productos para mascotas con mascotas de verdad, en estudio.",
 hero="g0a8317", hero_btn="Cotizar sesión con mascota",
 aside="Producto con mascota incluido en la sesión de producto, con cotización según tu proyecto.",
 sections=[
  dict(id="por-que", h="El producto, en su dueño", toc="Por qué con mascota", blocks=[
   ("p", "Quien compra un collar, una cama o un juguete se está imaginando a su propio perro o gato con eso. La foto con mascota le ahorra ese paso. Muestra el tamaño, cómo queda puesto y, sobre todo, cómo se siente."),
   ("quote", "La mascota no es el adorno de la foto. Es la prueba de que el producto funciona."),
   ("p", "Es algo que casi ningún estudio ofrece porque pide paciencia y tiempo. Aquí va <strong>incluido en todos los paquetes</strong>, junto con el manejo básico de la mascota."),
  ]),
  dict(id="productos", h="Qué productos se fotografían así", toc="Productos", blocks=[
   ("list", ["Collares, arneses y correas.", "Camas, cojines y mantas.", "Juguetes y accesorios.", "Ropa para mascotas.", "Comederos, empaques de alimento y snacks."]),
   ("pair", "mg-9113", "mg-9230", "Un juguete de plumas en acción y un gatito en reposo, sobre fondo blanco."),
  ]),
  dict(id="sesion", h="Cómo es la sesión", blocks=[
   ("steps", [("La mascota llega con calma", "Conoce el estudio sin prisa. Un animal tranquilo da mejores fotos que uno apurado."),
              ("Primero, el producto solo", "Así aseguramos la foto limpia de catálogo antes de empezar con la mascota."),
              ("Después, con la mascota", "Con premios, juguetes y tiempo. La luz ya está lista para no perder el momento."),
              ("Selección y color", "Eliges las fotos, retoco el color y te entrego por Google Drive.")]),
   ("img", "g0a4282", "Retrato de un perro collie sonriendo sobre fondo negro."),
   ("cta", "¿Tienes una marca para mascotas?", "Cuéntame qué productos tienes y si tu marca ya tiene mascota. Armamos la sesión.", "Cotizar con mascota"),
  ]),
  dict(id="precio", h="Precio", blocks=[
   ("prices",),
   ("p", "El precio es el mismo con o sin mascota, y el manejo básico del animal está incluido. Si tu marca tiene su propia mascota o modelo, mejor: se nota en las fotos."),
  ]),
 ],
 faq=[
  ("¿Puedo llevar a mi propia mascota?", "Sí, y es lo ideal si tu marca ya tiene una. En el estudio me encargo del manejo básico durante la sesión."),
  ("¿Cuesta más una sesión con mascota?", "No. Producto con mascota está incluido en la sesión de producto, que se cotiza según el número de fotos."),
  ("¿Fotografías gatos también?", "Sí, perros y gatos. Los gatos piden más paciencia, por eso se planifica más tiempo con ellos."),
  ("¿Y si la mascota no coopera?", "Se trabaja a su ritmo, con pausas. Por eso primero se hacen las fotos del producto solo."),
 ],
 related=["/fotografia-de-producto/precios/", "/fotografia-para-ecommerce/", "/precios/"],
 cats=[PETS, PROD],
 end=("Tu producto, con su mejor modelo.", "Cuéntame qué vendes y quién viene a la sesión. Te confirmo fecha y paquete."),
),

# 6 ---------------------------------------------------------------------------
dict(path="/fotografia-para-restaurantes/", kind="service", date=D,
 rooms=["food"],
 kicker="Servicio · Gastronomía", serviceType="Fotografía para restaurantes",
 h1="Fotografía para restaurantes",
 title="Fotografía para restaurantes y menús en Guatemala | Sebas Bregni Photography",
 desc="Fotografía para restaurantes en Guatemala: fotos para menú, redes y delivery, platos, bebidas, cocina y ambiente, en tu propio local. Cotización a medida.",
 lead="Fotos que dan hambre. Platos, bebidas, cocina y ambiente para tu menú, tus redes y las apps de delivery, hechas en tu propio restaurante.",
 hero="mg-5954", hero_btn="Cotizar para mi restaurante", card="g0a7916",
 aside="Fotos para menú, redes y delivery, en tu restaurante.",
 sections=[
  dict(id="para-que", h="Para qué las vas a usar", toc="Usos", blocks=[
   ("p", "Antes de mover una luz, conviene saber dónde va a salir cada foto. Una carta impresa, una app de delivery, el perfil de Instagram y la página web piden encuadres distintos: cenital para el menú, cerrado para el detalle, abierto para el ambiente."),
   ("list", ["<strong>Menú y delivery</strong>: cada plato limpio, reconocible y con su color real.",
             "<strong>Redes sociales</strong>: manos, vapor, la salsa cayendo. Movimiento.",
             "<strong>Ambiente</strong>: la barra, la terraza, la mesa puesta.",
             "<strong>El equipo</strong>: la cocina trabajando, el huerto, el horno."]),
  ]),
  dict(id="platos", h="Platos que se ven como saben", toc="Los platos", blocks=[
   ("pair", "g0a7916", "g0a8002", "Pizza al horno de leña, vista cenital."),
   ("p", "La comida dura poco frente a la cámara: el queso se endurece, las hojas se marchitan, el hielo se derrite. Por eso la luz se arma antes de que el plato salga de la cocina, y cuando llega se fotografía en minutos."),
   ("quote", "La foto de un plato tiene unos minutos de vida. La luz tiene que estar lista antes de que salga de la cocina."),
  ]),
  dict(id="cocina-y-ambiente", h="La cocina y el lugar también venden", toc="Cocina y ambiente", blocks=[
   ("p", "La gente no solo elige qué comer, elige dónde. Las manos estirando la masa, el chef con la canasta recién cosechada o una terraza frente al lago cuentan lo que un plato solo no puede."),
   ("img", "mg-1381", "Desayuno en una terraza frente al lago de Atitlán y el volcán."),
   ("pair", "g0a7955", "mg-1788", "La masa entre las manos y el huerto: la historia detrás del plato."),
   ("cta", "¿Renuevas el menú o abres un local?", "Dime cuántos platos tienes, si necesitas ambiente y para cuándo. Te mando una cotización a medida.", "Cotizar mi menú"),
  ]),
  dict(id="como-trabajamos", h="Cómo trabajamos en tu local", toc="El día de la sesión", blocks=[
   ("steps", [("Lista de platos", "Me mandas el menú y marcamos qué se fotografía y en qué orden."),
              ("Horario sin clientes", "La sesión se hace con el restaurante cerrado o en horas tranquilas."),
              ("Tu cocina prepara, yo fotografío", "Plato por plato, con la luz ya montada en una mesa."),
              ("Ambiente y equipo al final", "Cuando la cocina se libera, fotografío el lugar y a la gente.")]),
   ("p", "Los platos los emplata tu cocina, que es quien mejor los conoce. Si el proyecto pide food styling, lo hablamos en la cotización."),
  ]),
  dict(id="precio", h="Cuánto cuesta", blocks=[
   ("p", "Las sesiones en restaurante se cotizan a medida, porque dependen del número de platos, de si incluyen ambiente y equipo, y de si hace falta video. Si en cambio tienes productos empacados (salsas, café, panadería) que pueden venir al estudio, aplican los <a href=\"/fotografia-de-producto/precios/\">paquetes de producto</a>, con cotización según tu proyecto."),
   ("pair", "mg-0993", "mg-6033", "Postre y tacos: el detalle que se comparte en redes."),
  ]),
 ],
 faq=[
  ("¿Cuánto cobra un fotógrafo de comida en Guatemala?", "Depende de cuántos platos, si se fotografía ambiente y si lleva video. Las sesiones en restaurante se cotizan a medida; productos empacados en estudio se cotizan según el proyecto."),
  ("¿Las fotos se hacen en mi restaurante?", "Sí. Llevo la luz a tu local y fotografío con tu cocina preparando los platos."),
  ("¿Incluye food styling?", "Los platos los emplata tu equipo de cocina. Si necesitas food styling, se define en la cotización."),
  ("¿Sirven para apps de delivery?", "Sí. Se planifican tomas limpias y reconocibles para menú y delivery, y otras con más ambiente para redes."),
 ],
 related=["/precios/", "/fotografia-publicitaria/", "/articulos/cuanto-cuesta-un-fotografo-en-guatemala/"],
 cats=[FOOD, VID],
 end=("Que tu menú dé hambre.", "Mándame tu carta y dime para cuándo. Te respondo con una propuesta para tu local."),
),

# 8 ---------------------------------------------------------------------------
dict(path="/fotografia-para-marcas-de-ropa/", kind="service", date=D,
 rooms=["people"],
 kicker="Servicio · Moda", serviceType="Fotografía de ropa y accesorios",
 h1="Fotografía para marcas de ropa",
 title="Fotografía para marcas de ropa y accesorios en Guatemala | Sebas Bregni",
 desc="Fotografía de ropa, carteras y accesorios con modelo en estudio en Guatemala: lookbook, catálogo, e-commerce y campaña para marcas de moda.",
 lead="Una prenda colgada no vende igual que una prenda en movimiento. Fotografío ropa, carteras y accesorios con modelo, en estudio, para catálogo, tienda y campaña.",
 hero="mg-6547", hero_btn="Cotizar sesión de moda", card="g0a5085",
 aside="Lookbook, catálogo y campaña con modelo en estudio.",
 sections=[
  dict(id="que-necesitas", h="Lookbook, catálogo o campaña", toc="Qué necesitas", blocks=[
   ("p", "Las tres se confunden y no son lo mismo. El <strong>catálogo</strong> muestra cada prenda clara, de frente y de espalda, para que se pueda comprar. El <strong>lookbook</strong> cuenta la colección: cómo se combina, cómo se lleva. La <strong>campaña</strong> vende la idea de la marca con pocas fotos muy fuertes."),
   ("pair", "g0a5085", "mg-6375", "Cartera roja con blazer negro y bolso de rafia sobre fondo beige."),
  ]),
  dict(id="con-modelo", h="Por qué con modelo", blocks=[
   ("p", "Con modelo se ve la caída de la tela, el largo real y cómo se mueve. Eso responde las dudas que generan devoluciones. Una toma en movimiento, una chaqueta lanzada al aire, un giro, hace además que la foto se detenga en el feed."),
   ("img", "mg-1022", "Modelo en movimiento lanzando una chaqueta de cuero en estudio."),
   ("quote", "La ropa se compra por cómo se mueve, no por cómo cuelga."),
  ]),
  dict(id="color", h="Color fiel, de la tela a la pantalla", toc="Color fiel", blocks=[
   ("p", "El reclamo más común de una tienda de ropa es que la prenda llegó de otro color. En estudio controlo la luz para que el tono que ves en la foto sea el de la tela, y cada foto se entrega con retoque de color."),
   ("p", "Los fondos (blanco, rojo, rosado, verde y celeste) sirven para separar colecciones o darle a una campaña su propio color."),
   ("pair", "g0a7646", "g0a7515", "Vestido metálico sobre rosado y kimono floral: el fondo como parte de la idea."),
   ("cta", "¿Viene una colección nueva?", "Dime cuántas prendas o looks son y si necesitas catálogo, lookbook o campaña. Armo la cotización.", "Cotizar mi colección"),
  ]),
  dict(id="accesorios", h="Carteras y accesorios", blocks=[
   ("p", "Las carteras, los sombreros y la bisutería se fotografían dos veces: solos, como producto, y en la modelo, para ver la escala. En la mano, al hombro o junto al rostro, cada accesorio tiene su lugar natural."),
   ("pair", "g0a4791", "g0a4649", "Cartera tejida en la mano y bolsa de cuero en la modelo."),
  ]),
  dict(id="precio", h="Cómo se cotiza", blocks=[
   ("p", "Las sesiones de moda se cotizan a medida según el número de looks o fotos finales, si la marca trae modelo o hay que buscarla, y si se necesita maquillaje o video. Los accesorios fotografiados solos como producto entran en los <a href=\"/fotografia-de-producto/precios/\">paquetes de estudio</a>, con cotización según tu proyecto."),
  ]),
 ],
 faq=[
  ("¿Cuánto cuesta una sesión de fotos para una marca de ropa?", "Depende del número de looks, de la modelo y de si lleva maquillaje o video, por eso se cotiza a medida. Los accesorios solos en estudio se cotizan según el proyecto."),
  ("¿Y la modelo?", "Se define en la cotización, según si la marca ya trabaja con una modelo o no."),
  ("¿Cuál es la diferencia entre lookbook y catálogo?", "El catálogo muestra cada prenda clara para comprarla; el lookbook cuenta la colección y cómo se combina."),
  ("¿Fotografían ropa sin modelo?", "Sí, como producto en estudio. Con modelo se ve mejor la caída y el tamaño real."),
 ],
 related=["/fotografia-para-ecommerce/", "/fotografia-publicitaria/", "/precios/"],
 cats=[MODA, PROD, VID],
 end=("Tu colección, en movimiento.", "Cuéntame cuántos looks son y para cuándo la lanzas."),
),

# 38 --------------------------------------------------------------------------
dict(path="/articulos/cuanto-cuesta-un-fotografo-en-guatemala/", kind="article", date=D,
 rooms=["objects", "people", "food"],
 kicker="Artículo · Precios", about=["Fotografía profesional", "Precios", "Guatemala"],
 h1="Cuánto cuesta un fotógrafo en Guatemala",
 title="¿Cuánto cobra un fotógrafo en Guatemala? Precios reales | Sebas Bregni",
 desc="Cuánto cobra un fotógrafo profesional en Guatemala, de qué depende el precio y cómo comparar cotizaciones, con los precios reales de un estudio de producto.",
 lead="Es la pregunta que más se busca y la que menos gente responde con números. Aquí van los míos, de qué depende el precio de cualquier fotógrafo y cómo comparar dos cotizaciones sin equivocarte.",
 hero="mg-6168", hero_btn="Ver mis precios",
 aside="Producto en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="respuesta-corta", h="La respuesta corta", blocks=[
   ("p", "No hay una tarifa única. Una boda, un retrato para LinkedIn y una campaña de producto son trabajos distintos y se cobran distinto. No publico precios, pero sí te explico de qué depende mi cotización:"),
   ("prices",),
   ("p", "Eso define una <strong>sesión de producto en estudio</strong>, con retoque de color y entrega por Google Drive. Todo lo demás (campañas con modelo, restaurantes, locaciones, video) se cotiza a medida. Más detalle en <a href=\"/precios/\">precios</a>."),
  ]),
  dict(id="de-que-depende", h="De qué depende el precio", blocks=[
   ("p", "Cuando un fotógrafo arma una cotización, está sumando más o menos lo mismo, lo diga o no:"),
   ("steps", [("Las fotos finales", "No las que se disparan, sino las que se entregan editadas. Es la unidad más justa para comparar."),
              ("El lugar", "Un estudio con luz montada es más eficiente que llevar todo a una locación."),
              ("La producción", "Modelos, maquillaje, estilismo, food styling, utilería. Cada persona extra suma."),
              ("La postproducción", "Retoque de color, limpieza, composiciones. No es lo mismo ajustar color que rehacer un fondo."),
              ("El uso", "Una foto para redes no es lo mismo que una valla nacional.")]),
   ("quote", "Comparar precios por hora es engañoso. Compara cuántas fotos terminadas recibes."),
  ]),
  dict(id="comparar", h="Cómo comparar dos cotizaciones", toc="Comparar cotizaciones", blocks=[
   ("p", "Dos presupuestos con el mismo total pueden ser muy distintos. Antes de elegir, revisa que respondan lo mismo:"),
   ("list", ["¿Cuántas <strong>fotos finales</strong> entregan?",
             "¿Incluye <strong>retoque</strong>? ¿De qué tipo?",
             "¿Cuántas <strong>rondas de cambios</strong> hay y cuánto cuesta una extra?",
             "¿En qué <strong>formato</strong> y por qué medio se entrega?",
             "¿Cuánto es el <strong>anticipo</strong> y cuándo se paga el resto?",
             "¿Qué pasa si hay que <strong>mover la fecha</strong>?"]),
   ("p", "En mi caso: fotos finales con retoque de color, dos rondas de cambios incluidas (las adicionales se cotizan aparte), JPG en alta resolución por Google Drive, y 50% de anticipo."),
   ("cta", "¿Quieres comparar con la mía?", "Mándame lo que necesitas y te devuelvo una cotización con todo eso por escrito.", "Pedir cotización"),
  ]),
  dict(id="lo-barato", h="Lo barato y lo caro", blocks=[
   ("p", "Una foto barata que no vende es cara. Una foto cara que nunca vas a usar, también. La pregunta útil no es cuánto cuesta el fotógrafo sino cuánto trabajo le van a hacer las fotos: cuántos meses en tu tienda, en cuántos anuncios, en cuántas publicaciones."),
   ("img", "g0a0187", "Joyería sobre flores de ave del paraíso."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
  dict(id="iva", h="IVA, anticipo y otros detalles", toc="IVA y anticipo", blocks=[
   ("p", "Revisa siempre si el precio incluye IVA. Pide que la cotización lo diga por escrito. Lo normal es apartar la fecha con un anticipo; el mío es del 50%."),
  ]),
 ],
 faq=[
  ("¿Cuánto cobra un fotógrafo en Guatemala?", "Depende del tipo de trabajo. Como referencia real: en mi estudio, una sesión de producto se cotiza según cuántas fotos finales necesitas y cuántos productos son."),
  ("¿Cuánto cobra un fotógrafo por hora?", "Muchos fotógrafos comerciales no cobran por hora sino por fotos finales. Yo cobro por fotos finales entregadas."),
  ("¿Qué debe incluir una cotización de fotografía?", "Número de fotos finales, tipo de retoque, rondas de cambios, formato de entrega, anticipo y condiciones de cambio de fecha."),
  ("¿El precio incluye IVA?", "Depende del fotógrafo. Pide que la cotización lo diga por escrito; en la mía siempre va claro."),
 ],
 related=["/precios/", "/fotografia-de-producto/precios/", "/articulos/como-elegir-fotografo-de-producto/"],
 cats=[PROD, FOOD, MODA],
 end=("Precio claro desde el primer mensaje.", "Cuéntame qué necesitas fotografiar. Te respondo con un número, no con un rango."),
),

# 42 --------------------------------------------------------------------------
dict(path="/articulos/como-elegir-fotografo-de-producto/", kind="article", date=D,
 rooms=["objects", "jewelry"],
 kicker="Artículo · Contratación", about=["Fotografía de producto", "Guatemala"],
 h1="Cómo elegir fotógrafo de producto en Guatemala",
 title="Cómo elegir fotógrafo de producto en Guatemala | Sebas Bregni Photography",
 desc="Qué revisar antes de contratar un fotógrafo de producto en Guatemala: portafolio, luz, consistencia, estudio, entregables y las preguntas que conviene hacer antes de cotizar.",
 lead="Lo que conviene revisar antes de contratar, más allá del precio. Seis cosas que se ven en un portafolio y las preguntas que casi nadie hace antes de cotizar.",
 hero="g0a0005", hero_btn="Cotizar con Sebas",
 aside="Fotografía de producto en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="portafolio", h="Mira el portafolio con lupa", toc="El portafolio", blocks=[
   ("p", "Un portafolio dice más que cualquier promesa. No te quedes con la impresión general: busca un producto parecido al tuyo y míralo de cerca. ¿Se ve la textura? ¿El color es creíble? ¿Hay un reflejo feo en el vidrio o en el metal?"),
   ("pair", "citizen-3", "g0a0177", "Metal, cristal y piedra: los materiales difíciles delatan al fotógrafo."),
   ("quote", "Fíjate en el metal y el vidrio. Ahí es donde se nota quién controla la luz."),
  ]),
  dict(id="consistencia", h="Busca consistencia, no una foto suelta", toc="Consistencia", blocks=[
   ("p", "Cualquiera tiene una foto buena. Lo difícil es que diez fotos de una misma serie se vean como una familia: misma luz, mismo blanco, misma distancia. Si vendes en línea, eso es lo que hace que tu catálogo se vea profesional."),
   ("pair", "mg-1864", "mg-1991", "Serie de color: misma luz, distinto fondo."),
  ]),
  dict(id="tu-sector", h="Que haya hecho algo parecido", toc="Tu tipo de producto", blocks=[
   ("p", "Joyería, comida, ropa y tecnología piden técnicas distintas. Un fotógrafo de bodas excelente puede no saber qué hacer con un anillo sobre fondo negro. Pide ver trabajo de tu tipo de producto o de uno con materiales parecidos."),
   ("list", ["<a href=\"/fotografia-de-joyeria-y-relojes/\">Joyería y relojes</a>: macro y reflejos.",
             "<a href=\"/fotografia-para-restaurantes/\">Comida</a>: rapidez y color apetitoso.",
             "<a href=\"/fotografia-para-marcas-de-ropa/\">Ropa</a>: modelo, caída y color de la tela.",
             "<a href=\"/fotografia-de-producto/con-mascotas/\">Productos para mascotas</a>: paciencia."]),
  ]),
  dict(id="preguntas", h="Las preguntas antes de cotizar", toc="Qué preguntar", blocks=[
   ("steps", [("¿Cuántas fotos finales recibo?", "No cuántas se disparan."),
              ("¿Qué retoque incluye?", "Color, limpieza, fondo. Que quede por escrito."),
              ("¿Cuántas rondas de cambios?", "Y cuánto cuesta una más."),
              ("¿Dónde se hace?", "Estudio propio, alquilado o en tu local."),
              ("¿Cómo y en qué formato entregan?", "JPG, tamaño, por qué medio.")]),
   ("cta", "Hazme esas preguntas a mí", "Te respondo cada una por escrito, con precio y fecha.", "Pedir cotización"),
  ]),
  dict(id="precio-publico", h="Desconfía del precio escondido", toc="Precio claro", blocks=[
   ("p", "Pide una cotización por escrito que diga cuántas fotos son, qué incluye y cuándo se entregan. Si el precio no viene claro, pregunta. Aquí explico <a href=\"/fotografia-de-producto/precios/\">de qué depende el precio</a> de una sesión en estudio."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Qué debo revisar en el portafolio de un fotógrafo de producto?", "Productos parecidos al tuyo, la calidad de la textura y el color, el control de reflejos en metal y vidrio, y que las series se vean consistentes."),
  ("¿Es mejor un fotógrafo con estudio propio?", "Para producto, un estudio con luz montada da más control y consistencia. Para comida o ambientes, a veces conviene ir a la locación."),
  ("¿Cuánto cuesta un fotógrafo de producto en Guatemala?", "En mi estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son."),
 ],
 related=["/fotografia-de-producto/precios/", "/articulos/que-es-la-fotografia-de-producto/", "/fotografia-publicitaria/"],
 cats=[PROD, JOY],
 end=("Mira el portafolio. Después hablamos.", "Si te gusta lo que ves en la galería, escríbeme y armamos tu sesión."),
),

# 44 --------------------------------------------------------------------------
dict(path="/articulos/que-es-la-fotografia-de-producto/", kind="article", date=D,
 rooms=["objects"],
 kicker="Artículo · Guía", about=["Fotografía de producto"],
 h1="Qué es la fotografía de producto",
 title="Qué es la fotografía de producto (y por qué tu celular no alcanza) | Sebas Bregni",
 desc="Qué es la fotografía de producto, qué tipos existen (fondo blanco, color, bodegón, uso) y por qué un celular no alcanza para vender, explicado con fotos reales.",
 lead="Es la foto que hace el trabajo del vendedor cuando el cliente no puede tocar lo que compra. Qué es, qué tipos hay y por qué el celular se queda corto.",
 hero="g0a3455", hero_btn="Cotizar fotos de producto",
 aside="Fotos de producto en estudio: 5, 10 o 15 fotos, con cotización según tu proyecto.",
 sections=[
  dict(id="definicion", h="Una definición sin rodeos", toc="Qué es", blocks=[
   ("p", "La fotografía de producto es la que se hace para mostrar y vender un objeto: una lata, un reloj, un perfume, una cartera. Su trabajo es que el cliente entienda <strong>qué es, cómo es y por qué lo quiere</strong>, sin tenerlo en la mano."),
   ("quote", "Una foto de producto es un vendedor que nunca se cansa."),
  ]),
  dict(id="tipos", h="Los tipos que más se usan", toc="Tipos", blocks=[
   ("steps", [("Fondo blanco", "Limpia, sin distracciones. La de las fichas de tienda y los marketplaces."),
              ("Fondo de color", "Le da carácter a la marca. Ideal para campaña y redes."),
              ("Bodegón o still life", "El producto en una composición con objetos, flores o texturas."),
              ("Detalle o macro", "Texturas, acabados, mecanismos. Donde se ve la calidad."),
              ("En uso o con modelo", "La escala real y la emoción. Incluye mascotas, si tu marca es pet.")]),
   ("pair", "g0a3428", "mg-6168", "Fondo blanco y bodegón: el mismo oficio, dos usos distintos."),
  ]),
  dict(id="celular", h="Por qué tu celular no alcanza", toc="El celular", blocks=[
   ("p", "Un celular moderno toma fotos muy buenas. El problema no es la cámara, es la luz. El celular está hecho para mejorar escenas automáticamente: sube sombras, satura colores y suaviza texturas. En un producto, eso significa colores que no son reales y materiales que se ven de plástico."),
   ("list", ["<strong>Reflejos:</strong> en metal, vidrio y superficies brillantes, el reflejo se controla con la luz, no con un filtro.",
             "<strong>Color:</strong> si la foto no muestra el tono real, llegan devoluciones.",
             "<strong>Consistencia:</strong> veinte fotos hechas en días distintos no se ven como un catálogo."]),
   ("img", "citizen-1", "Cronógrafo de perfil sobre negro: el metal se dibuja con la luz."),
   ("quote", "El problema casi nunca es la cámara. Es la luz."),
   ("cta", "¿Tu producto merece algo mejor que el celular?", "Una sesión en estudio cuesta menos de lo que imaginas. Te cuento cómo sería con tu producto.", "Cotizar mi producto"),
  ]),
  dict(id="como-se-hace", h="Cómo se hace en estudio", toc="En el estudio", blocks=[
   ("p", "Primero se elige el fondo: en mi estudio hay blanco, rojo, rosado, verde y celeste. Después se arma la luz para el material: amplia y suave para lo mate, controlada y con recortes para lo brillante. Se fotografía, se elige y cada foto recibe su retoque de color antes de entregarse."),
   ("pair", "mg-1965", "mg-1864", "Mismo dispositivo, dos fondos de color."),
  ]),
  dict(id="precio", h="Cuánto cuesta", blocks=[
   ("prices",),
   ("p", "Lo explico con más detalle en <a href=\"/fotografia-de-producto/precios/\">precios de fotografía de producto</a> y, si vendes en línea, en <a href=\"/fotografia-para-ecommerce/\">fotografía para e-commerce</a>."),
  ]),
 ],
 faq=[
  ("¿Qué es la fotografía de producto?", "Es la fotografía hecha para mostrar y vender un objeto: catálogo, tienda en línea, anuncios y redes."),
  ("¿Qué tipos de fotografía de producto existen?", "Las más usadas son fondo blanco, fondo de color, bodegón o still life, detalle o macro, y producto en uso o con modelo."),
  ("¿Puedo hacer fotos de producto con el celular?", "Para empezar, sí. Para vender en serio, el celular se queda corto en reflejos, color real y consistencia entre fotos."),
  ("¿Cuánto cuesta una sesión de fotografía de producto?", "Se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son."),
 ],
 related=["/fotografia-de-producto/precios/", "/fotografia-para-ecommerce/", "/articulos/como-elegir-fotografo-de-producto/"],
 cats=[PROD, JOY, PETS],
 end=("Tu producto, como de verdad es.", "Mándame una foto con el celular de lo que vendes y te digo cómo lo fotografiaría."),
),
]
