"""Artículos del blog (/articulos/<slug>/), tanda 2 en adelante. Plantilla: seo_guides.py.

Mismas reglas que seo_content.py (SEBAS-BREGNI-PROYECTO.md): nunca inventar clientes, cifras,
años ni testimonios. Precios solo los del estudio (Q900 / Q1,200 / Q1,500 + IVA). Video, comida,
hoteles y bodas: "se cotiza a medida". Quotes = frases propias del texto o "Light, built for brands.".
Marcas en las fotos = proyectos del portafolio, no clientes. Los enlaces del texto solo apuntan a
páginas que existen (tools/check_links: ver la sección 7 del .md maestro).
Numeración en los comentarios = número en SEO-KEYWORDS.md, sección 10.
"""
from seo_content import D, PROD, JOY, FOOD, MODA, PETS, MOTO, VID

BODAS = ("Fotografía de bodas", "/fotografia-de-bodas/")
NAT = ("Fotografía de naturaleza", "/fotografia-de-naturaleza/")


def a(path, text):
    return f'<a href="{path}">{text}</a>'


PRECIOS = a("/precios/", "precios")
PPROD = a("/fotografia-de-producto/precios/", "precios de fotografía de producto")
ECOM = a("/fotografia-para-ecommerce/", "fotografía para e-commerce")
REST = a("/fotografia-para-restaurantes/", "fotografía para restaurantes")
ROPA = a("/fotografia-para-marcas-de-ropa/", "fotografía para marcas de ropa")
PUB = a("/fotografia-publicitaria/", "fotografía publicitaria")
MASC = a("/fotografia-de-producto/con-mascotas/", "producto con mascotas")
VIDEO = a("/video-comercial/", "video comercial")
JOYA = a("/fotografia-de-joyeria-y-relojes/", "joyería y relojes")
CONTACT = a("/#contact", "formulario de cotización")

ARTICLES = [

# 39 --------------------------------------------------------------------------
dict(path="/articulos/cuanto-cuesta-la-fotografia-de-producto/", kind="article", date=D,
 rooms=["objects", "jewelry"],
 kicker="Artículo · Precios", about=["Fotografía de producto", "Precios", "Guatemala"],
 h1="Cuánto cuesta la fotografía de producto y de qué depende",
 title="Cuánto cuesta la fotografía de producto y de qué depende",
 desc="Qué hace subir o bajar el precio de una foto de producto en Guatemala: cantidad, material, fondo, retoque, modelo y uso. Con los precios reales de un estudio.",
 lead="Dos productos del mismo tamaño pueden costar distinto de fotografiar. Te explico qué mueve el precio, qué no debería moverlo y cuánto cuesta en mi estudio.",
 hero="mg-1864", card="citizen-3", hero_btn="Cotizar mis productos",
 aside="Producto en estudio: 5, 10 o 15 fotos desde Q900 + IVA.",
 sections=[
  dict(id="punto-de-partida", h="El punto de partida", toc="Mis precios", blocks=[
   ("p", "Empiezo por el número, porque es lo que viniste a buscar. En mi estudio la fotografía de producto se cobra por fotos finales, con tres paquetes cerrados:"),
   ("prices",),
   ("p", "Eso cubre la gran mayoría de productos que llegan al estudio: latas, cosmética, accesorios, dispositivos, joyería, productos para mascotas. Lo que sigue explica por qué otros trabajos se salen de ese molde y cómo pensar el precio de cualquier fotógrafo, no solo el mío."),
  ]),
  dict(id="cantidad", h="La cantidad manda", toc="Cuántas fotos", blocks=[
   ("p", "El factor que más pesa es cuántas fotos terminadas necesitas. Montar la luz, probar el fondo y encontrar el ángulo toma casi lo mismo para una foto que para cinco. Por eso el precio por foto baja con el volumen: <strong>Q180</strong> en el paquete de 5, <strong>Q120</strong> en el de 10 y <strong>Q100</strong> en el de 15."),
   ("p", "Un consejo práctico: antes de pedir cotización, cuenta. Cuántos productos, cuántas variantes de color y cuántas tomas de cada uno (frente, perfil, detalle). Con ese número cualquier fotógrafo te puede dar un precio cerrado."),
   ("quote", "La pregunta no es cuánto cuesta una foto. Es cuántas fotos necesitas de verdad."),
  ]),
  dict(id="material", h="El material del producto", toc="El material", blocks=[
   ("p", "Una caja de cartón mate se ilumina rápido. Un reloj con cristal curvo, una botella de vidrio o un anillo pulido no. En esos materiales, todo lo que hay alrededor se refleja: la cámara, las luces, el techo. Controlar eso es la mitad del oficio."),
   ("pair", "citizen-3", "g0a3455", "Cristal, metal y gotas: superficies que reflejan todo lo que las rodea."),
   ("p", "En mi caso el precio del paquete no cambia por el material, pero en el mercado vas a ver que la joyería y el vidrio suelen cotizarse más alto. Si quieres ver cómo se resuelve, lo explico en " + JOYA + "."),
  ]),
  dict(id="lo-que-suma", h="Lo que suma al presupuesto", toc="Lo que suma", blocks=[
   ("steps", [("Modelo o manos", "Una persona en la foto suma su tarifa y, a veces, maquillaje."),
              ("Locación", "Salir del estudio implica traslado y montaje de luz en otro lugar."),
              ("Estilismo y utilería", "Flores, telas, superficies o comida para armar un bodegón."),
              ("Retoque avanzado", "Componer varias tomas, cambiar fondos o limpiar a fondo un producto rayado."),
              ("Video", "Un reel del mismo producto se cotiza aparte.")]),
   ("p", "Hay cosas que en mi estudio no suman: cambiar de fondo entre los cinco disponibles (blanco, rojo, rosado, verde y celeste) y fotografiar el producto con una mascota. Las dos van incluidas. Cómo funciona lo de la mascota está en " + MASC + "."),
   ("cta", "¿Quieres un número para tus productos?", "Mándame la lista y una foto de celular de cada uno. Te respondo con el paquete que te conviene.", "Cotizar mis productos"),
  ]),
  dict(id="uso", h="Dónde va a vivir la foto", toc="El uso", blocks=[
   ("p", "Una foto para la ficha de una tienda en línea y una foto para una valla en carretera no se trabajan igual. La segunda pide más resolución, más cuidado en cada borde y a veces más tomas para elegir. Cuando el uso es grande, lo normal es que la cotización lo refleje."),
   ("img", "mg-1991", "Producto sobre fondo de color, pensado para campaña y redes."),
   ("quote", "Una foto que trabaja un año en tu tienda se paga sola muchas veces."),
  ]),
  dict(id="comparar", h="Cómo comparar precios sin equivocarte", toc="Comparar", blocks=[
   ("list", ["Compara <strong>precio por foto final</strong>, no por hora ni por sesión.",
             "Pregunta qué <strong>retoque</strong> incluye cada foto.",
             "Revisa cuántas <strong>rondas de cambios</strong> hay. En mi caso, dos incluidas y Q150 cada ronda extra.",
             "Confirma el <strong>formato de entrega</strong>: yo entrego JPG en alta resolución por Google Drive, sin RAW.",
             "Mira si el precio <strong>incluye IVA</strong>. Los míos no: con el 12% quedan en Q1,008, Q1,344 y Q1,680."]),
   ("p", "Si quieres una visión más amplia del mercado, la tienes en " + a("/articulos/cuanto-cuesta-un-fotografo-en-guatemala/", "cuánto cuesta un fotógrafo en Guatemala") + ". Y si todavía estás eligiendo con quién trabajar, en " + a("/articulos/como-elegir-fotografo-de-producto/", "cómo elegir fotógrafo de producto") + "."),
  ]),
 ],
 faq=[
  ("¿Cuánto cuesta una foto de producto en Guatemala?", "En mi estudio, entre Q100 y Q180 por foto final según el paquete: Q900 + IVA por 5 fotos, Q1,200 + IVA por 10 y Q1,500 + IVA por 15."),
  ("¿Por qué la fotografía de joyería suele costar más?", "Porque el metal, las piedras y el cristal reflejan todo lo que los rodea y piden más tiempo de luz y de retoque. En mi estudio el precio del paquete es el mismo para cualquier producto."),
  ("¿Cambiar de fondo cuesta extra?", "No. Hay cinco fondos (blanco, rojo, rosado, verde y celeste) y cambiar entre ellos no tiene costo."),
  ("¿Qué no incluye el precio de la sesión de producto?", "Archivos RAW, rondas de cambios después de la segunda (Q150 cada una), modelo, locación y video. Esos se cotizan a medida."),
 ],
 related=["/fotografia-de-producto/precios/", "/articulos/que-es-la-fotografia-de-producto/", "/articulos/fotos-para-tienda-en-linea/"],
 cats=[PROD, JOY, PETS],
 end=("Un precio cerrado para tus productos.", "Dime qué vendes y cuántas fotos necesitas. Te respondo con el paquete y la fecha."),
),

# 40 --------------------------------------------------------------------------
dict(path="/articulos/cuanto-cuesta-un-video-publicitario/", kind="article", date=D,
 rooms=["moving-image", "motion"],
 kicker="Artículo · Video", about=["Video publicitario", "Precios", "Guatemala"],
 h1="Cuánto cuesta un video publicitario para tu marca en Guatemala",
 title="Cuánto cuesta un video publicitario en Guatemala | Sebas Bregni",
 desc="De qué depende el precio de un video publicitario en Guatemala: formatos, días de rodaje, locación, personas, música y edición. Cómo pedir una cotización.",
 lead="No te voy a dar un rango inventado. Te voy a explicar qué se paga en un video publicitario, qué lo encarece y qué datos tienes que tener listos para que te coticen bien.",
 hero="triumph-front", card="stark-front", hero_btn="Cotizar un video",
 aside="Video comercial y reels, cotizados a medida.",
 sections=[
  dict(id="por-que-varia", h="Por qué no hay un precio fijo", toc="Por qué varía", blocks=[
   ("p", "Un video de quince segundos para Instagram y un comercial de televisión comparten el nombre y poco más. Entre uno y otro cambian los días de rodaje, el número de personas, el equipo y las horas de edición. Por eso cualquier precio publicado sin conocer el proyecto es, en el mejor de los casos, una adivinanza."),
   ("p", "Lo que sí se puede hacer es entender las piezas que componen el presupuesto. Con eso vas a poder leer cualquier cotización, la mía o la de otro."),
   ("quote", "Un video no se cotiza por segundos. Se cotiza por todo lo que pasa antes y después de grabar."),
  ]),
  dict(id="piezas", h="Las piezas del presupuesto", toc="Qué se paga", blocks=[
   ("steps", [("Preproducción", "La idea, el guion o la lista de tomas, la búsqueda de locación y la organización del día."),
              ("Rodaje", "Cuántos días o medios días, y en cuántos lugares. Es lo que más mueve el número."),
              ("Personas", "Modelos, actores, maquillaje, estilismo o asistentes, si el video los pide."),
              ("Edición y color", "El montaje, la corrección de color y el ritmo. Un buen corte toma tiempo."),
              ("Música y sonido", "Una canción con licencia, música de biblioteca o diseño de sonido."),
              ("Versiones", "Cada formato extra (vertical, cuadrado, horizontal) o duración extra es trabajo de edición.")]),
   ("cta", "¿Ya tienes una idea para tu video?", "Cuéntame qué quieres mostrar, dónde se va a publicar y para cuándo lo necesitas. Te armo una propuesta con números.", "Hablar de mi video"),
  ]),
  dict(id="formatos", h="Formatos y versiones", toc="Formatos", blocks=[
   ("p", "Hoy casi ninguna marca necesita un solo video. Necesita el mismo mensaje en vertical para reels e historias, en horizontal para YouTube o la web, y a veces en cortes de seis, quince y treinta segundos. Planificar eso desde el principio cambia cómo se graba: se encuadra dejando aire para recortar sin perder el producto."),
   ("pair", "stark-front", "mg-2366", "Una moto en estudio: el plano general y el detalle que después se vuelve un corte corto."),
   ("p", "Si quieres profundizar en esto, lo explico en " + a("/articulos/formatos-de-video-para-redes-sociales/", "formatos de video para redes sociales") + "."),
  ]),
  dict(id="fotos-y-video", h="Fotos y video el mismo día", toc="Fotos + video", blocks=[
   ("p", "Muchas marcas hacen las fotos un día y el video otro, con dos equipos distintos y dos luces distintas. Cuando el mismo fotógrafo y filmmaker hace las dos cosas, la producción se puede planificar junta: el producto, la locación y la luz ya están armados. Las fotos y el video se ven como una sola campaña."),
   ("img", "triumph-34", "Una motocicleta iluminada como escultura: la misma luz sirve para la foto y para el video."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
   ("p", "En la sala Films de la galería hay ejemplos de video de producto, moda y ambiente. La página de " + VIDEO + " los reúne."),
  ]),
  dict(id="pedir-cotizacion", h="Qué mandar para pedir cotización", toc="Pedir cotización", blocks=[
   ("list", ["<strong>Qué se vende</strong>: el producto, el lugar o la marca.",
             "<strong>Dónde se va a publicar</strong>: redes, web, pauta, pantalla, televisión.",
             "<strong>Cuántas piezas y de qué duración</strong>, aunque sea aproximado.",
             "<strong>Dónde se graba</strong>: estudio, tu local o exteriores.",
             "<strong>Si hay personas en cámara.</strong>",
             "<strong>La fecha de salida</strong>, para saber cuánto tiempo hay para editar."]),
   ("p", "Con esa lista te puedo responder con un número concreto en lugar de un rango. El video se cotiza a medida, también cuando va junto a una sesión de fotos."),
   ("cta", "Mándame esa lista", "Aunque sea en un mensaje corto por Instagram. Te respondo con propuesta y precio.", "Pedir cotización de video"),
  ]),
 ],
 faq=[
  ("¿Cuánto cuesta un video publicitario en Guatemala?", "Depende de los días de rodaje, las personas en cámara, la locación, la música y cuántas versiones se editan. Por eso se cotiza a medida, con base en una lista de lo que necesitas."),
  ("¿Qué encarece más un video?", "Los días de rodaje y el número de personas en cámara y detrás de ella. Después, las versiones y formatos que hay que editar."),
  ("¿Puedo hacer fotos y video en la misma producción?", "Sí. Planificar las dos cosas juntas aprovecha el mismo día, la misma luz y el mismo producto, y la campaña se ve consistente."),
  ("¿Qué formatos de video necesito para redes?", "Lo más común es vertical 9:16 para reels, historias y TikTok, y horizontal 16:9 para YouTube y web. Conviene pedirlos desde el inicio."),
 ],
 related=["/fotografia-publicitaria/", "/articulos/como-hacer-un-video-comercial-de-producto/", "/precios/"],
 cats=[VID, MOTO, PROD],
 end=("Tu marca, en movimiento.", "Cuéntame qué quieres grabar y dónde se va a ver. Te respondo con una propuesta clara."),
),

# 41 --------------------------------------------------------------------------
dict(path="/articulos/fotos-para-menu-de-restaurante/", kind="article", date=D,
 rooms=["food"],
 kicker="Artículo · Restaurantes", about=["Fotografía gastronómica", "Restaurantes", "Menú"],
 h1="Fotos para el menú de tu restaurante: cuánto cuestan y cómo se hacen",
 title="Fotos para el menú de un restaurante: precio y cómo se hacen",
 desc="Cómo se hacen las fotos del menú de un restaurante en Guatemala, qué cambia el precio, cómo preparar a tu cocina y qué tomas pedir para carta, delivery y redes.",
 lead="Una foto de menú tiene un solo trabajo: que el plato se vea como sabe. Te cuento cómo se organiza la sesión en tu local, qué cambia el precio y qué preparar para que el día rinda.",
 hero="g0a8036", card="mg-5954", hero_btn="Cotizar fotos de mi menú",
 aside="Fotos para menú, delivery y redes, en tu restaurante.",
 sections=[
  dict(id="para-que", h="Primero, dónde se van a usar", toc="Dónde se usan", blocks=[
   ("p", "La misma hamburguesa se fotografía distinto para la carta impresa, para una app de delivery y para Instagram. En la carta se busca claridad; en el delivery, que se reconozca en un cuadrito pequeño; en redes, que haya algo de vida: una mano, vapor, la salsa cayendo."),
   ("list", ["<strong>Carta y menú digital</strong>: plato completo, limpio, con luz que respete el color.",
             "<strong>Apps de delivery</strong>: encuadre cerrado y cenital, que se lea en el celular.",
             "<strong>Redes y anuncios</strong>: detalle, movimiento y ambiente.",
             "<strong>Web y Google</strong>: los platos estrella, el lugar y el equipo."]),
  ]),
  dict(id="precio", h="Qué hace variar el precio", toc="El precio", blocks=[
   ("p", "Las sesiones en restaurante las cotizo a medida, porque cada menú es distinto. Lo que más pesa:"),
   ("steps", [("Cuántos platos", "Diez platos no toman lo mismo que cuarenta. Es lo primero que te voy a preguntar."),
              ("Cuántas tomas por plato", "Una cenital para la carta, o también un detalle y una toma con ambiente."),
              ("Si incluye el lugar y la gente", "Salón, barra, terraza, cocina trabajando, el chef."),
              ("Si lleva video", "Reels de la cocina o del emplatado se cotizan aparte."),
              ("Food styling", "Si los platos los emplata tu cocina o hace falta un estilista.")]),
   ("p", "Si lo que vendes son productos empacados (salsas, café, panadería, conservas) que pueden venir al estudio, entonces sí hay precio fijo: los paquetes de producto van de Q900 a Q1,500 + IVA. Están en " + PPROD + "."),
   ("cta", "¿Cuántos platos tiene tu carta?", "Mándame el menú y marca los que quieres fotografiar. Te respondo con una cotización a medida.", "Cotizar mi menú"),
  ]),
  dict(id="el-dia", h="Cómo es el día de la sesión", toc="El día", blocks=[
   ("p", "Lo ideal es hacerla con el restaurante cerrado o en horas muertas, con la cocina dedicada a la sesión. Yo llego antes, elijo la mesa con mejor luz natural o monto la mía, y dejo todo listo antes de que salga el primer plato."),
   ("steps", [("La cocina prepara un plato", "Como si fuera para el mejor cliente de la noche."),
              ("Se fotografía en minutos", "La luz ya está lista. La comida caliente o con hielo no espera."),
              ("Siguiente plato", "Mientras tanto, la cocina ya prepara el que sigue."),
              ("Al final, el lugar y el equipo", "Cuando la cocina se libera.")]),
   ("pair", "g0a7916", "g0a8002", "Dos pizzas en cenital: misma luz y mismo encuadre para que la carta se vea pareja."),
   ("quote", "La luz se arma antes de que el plato salga de la cocina. Después ya no hay tiempo."),
  ]),
  dict(id="preparar", h="Cómo preparar a tu cocina", toc="Preparación", blocks=[
   ("list", ["Ten <strong>ingredientes extra</strong> de los platos más vistosos, por si hay que repetir.",
             "Usa la <strong>vajilla real</strong> del restaurante: es parte de la identidad.",
             "Emplata un poco <strong>más compacto</strong> de lo normal; la cámara agranda los espacios vacíos.",
             "Las hojas verdes, el queso y las salsas al <strong>último momento</strong>.",
             "Define quién de tu equipo coordina la salida de platos."]),
   ("img", "mg-0993", "Salsa de chocolate cayendo sobre un pastel: el momento que se prepara para la cámara."),
  ]),
  dict(id="mas-que-platos", h="Más que platos", toc="Ambiente y equipo", blocks=[
   ("p", "La carta vende el plato, pero la gente también elige el lugar. Una o dos fotos del salón, de la terraza, de las manos que amasan o del huerto de donde salen las verduras le cuentan al cliente quién eres. Es lo que después usas en Google, en tu web y en las historias."),
   ("pair", "g0a7955", "mg-1788", "Las manos en la masa y el cocinero con la cosecha."),
   ("p", "Todo esto lo explico con más detalle, y con más fotos, en " + REST + ". Y si quieres conocer los tipos de fotografía de comida que existen, en " + a("/articulos/que-es-la-fotografia-gastronomica/", "qué es la fotografía gastronómica") + "."),
  ]),
 ],
 faq=[
  ("¿Cuánto cuestan las fotos para el menú de un restaurante?", "Depende del número de platos, de cuántas tomas lleva cada uno y de si se fotografía el lugar o se graba video. Las sesiones en restaurante se cotizan a medida; los productos empacados en estudio van de Q900 a Q1,500 + IVA."),
  ("¿Cuánto dura una sesión de fotos de menú?", "Depende de la cantidad de platos y del ritmo de la cocina. Lo que más ayuda es tener la lista de platos ordenada y la cocina dedicada a la sesión."),
  ("¿Quién emplata la comida?", "Tu propia cocina, que es quien mejor conoce los platos. Si el proyecto necesita food styling, se define en la cotización."),
  ("¿Qué foto sirve para apps de delivery?", "Una toma cerrada, casi siempre cenital, con el plato completo y el color real, que se entienda en un cuadro pequeño."),
 ],
 related=["/fotografia-para-restaurantes/", "/articulos/como-fotografiar-comida-en-un-restaurante/", "/articulos/que-es-la-fotografia-gastronomica/"],
 cats=[FOOD, VID],
 end=("Que tu carta dé hambre.", "Mándame el menú y la fecha que tienes en mente. Te respondo con una propuesta para tu local."),
),

# 43 --------------------------------------------------------------------------
dict(path="/articulos/fotos-para-tienda-en-linea/", kind="article", date=D,
 rooms=["objects", "people"],
 kicker="Artículo · E-commerce", about=["Fotografía para e-commerce", "Tienda en línea"],
 h1="Fotos para tienda en línea que venden",
 title="Fotos para tienda en línea que venden | Sebas Bregni",
 desc="Qué fotos necesita una tienda en línea para vender: la principal, ángulos, detalle, escala y fondo. Errores comunes y cómo lograr un catálogo consistente.",
 lead="En una tienda en línea, la foto hace el trabajo del vendedor, del probador y de la vitrina. Estas son las fotos que no pueden faltar y los errores que más ventas cuestan.",
 hero="g0a4974", card="g0a3428", hero_btn="Cotizar fotos para mi tienda",
 aside="15 fotos de producto por Q1,500 + IVA: Q100 por foto.",
 sections=[
  dict(id="cinco-fotos", h="Las cinco fotos de cada producto", toc="Las cinco fotos", blocks=[
   ("p", "No todos los productos necesitan cinco, pero esta es la lista con la que empiezo cualquier catálogo. Si una foto no responde una pregunta del cliente, sobra."),
   ("steps", [("La principal", "Producto completo, centrado, fondo limpio. Es la que aparece en el listado y decide el clic."),
              ("Los ángulos", "Frente, perfil, atrás. Lo que el cliente haría si lo tuviera en la mano."),
              ("El detalle", "La costura, el cierre, la textura, el grabado. Donde se nota la calidad."),
              ("La escala", "En una mano, puesto en alguien o junto a un objeto conocido. Así nadie se sorprende con el tamaño."),
              ("El uso", "El producto en su contexto: en la modelo, en la mesa, en la mascota.")]),
   ("pair", "g0a3428", "g0a4974", "Principal sobre blanco y escala en la mano."),
  ]),
  dict(id="errores", h="Los errores que más ventas cuestan", toc="Errores comunes", blocks=[
   ("list", ["<strong>Color equivocado.</strong> El cliente recibe un rojo que no es el de la foto y lo devuelve.",
             "<strong>Cada foto con una luz distinta.</strong> La tienda parece un mercado de pulgas, no una marca.",
             "<strong>Fondos con cosas.</strong> Una pared, una cortina o una mesa con migas distraen del producto.",
             "<strong>Sombras duras o fotos oscuras.</strong> Esconden justo lo que quieres mostrar.",
             "<strong>Una sola foto.</strong> Si el cliente no ve el producto por detrás, duda."]),
   ("quote", "El cliente no puede tocar el producto. Cada duda que la foto no resuelve es una venta que se pierde."),
   ("cta", "¿Tu tienda tiene alguno de estos errores?", "Mándame el enlace. Te digo qué fotos cambiaría primero y cuánto costaría.", "Revisar mi tienda"),
  ]),
  dict(id="consistencia", h="Consistencia: el secreto de un catálogo profesional", toc="Consistencia", blocks=[
   ("p", "Lo que separa una tienda profesional de una improvisada casi nunca es una foto espectacular. Es que todas se parecen: misma luz, mismo fondo, misma distancia, mismo blanco. En estudio eso se logra fijando la luz y la cámara y pasando los productos uno detrás de otro."),
   ("p", "Y cuando agregas productos meses después, se vuelve a montar la misma luz. La tienda sigue viéndose como una sola marca."),
   ("pair", "mg-1864", "mg-1965", "Misma luz, mismo ángulo, distinto fondo: una serie que se reconoce."),
  ]),
  dict(id="fondo", h="¿Fondo blanco o de color?", toc="El fondo", blocks=[
   ("p", "Para la ficha del producto y los marketplaces, blanco: es lo que se espera y deja el producto solo. Para la portada de la tienda, los banners y las redes, un color propio ayuda a que te reconozcan sin leer el nombre. En mi estudio hay cinco: blanco, rojo, rosado, verde y celeste."),
   ("img", "coke-red", "Fondo rojo para campaña: el color también es marca."),
   ("p", "Lo comparo con más detalle en " + a("/articulos/fondo-blanco-packshot-o-lifestyle/", "fondo blanco, packshot o lifestyle") + "."),
  ]),
  dict(id="cuantas-y-cuanto", h="Cuántas fotos y cuánto cuestan", toc="Cuánto cuesta", blocks=[
   ("p", "Una regla sencilla: multiplica tus productos por las tomas que necesitas de cada uno. Diez productos con tres tomas son treinta fotos. Para tiendas que empiezan, el paquete de 15 suele ser el punto de partida:"),
   ("prices",),
   ("p", "Catálogos más grandes se cotizan por volumen. Todo lo que hago para tiendas está en " + ECOM + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuántas fotos necesita cada producto en una tienda en línea?", "Entre tres y cinco: la principal sobre fondo limpio, uno o dos ángulos, un detalle y, si el tamaño no es obvio, una foto de escala o en uso."),
  ("¿Qué fondo es mejor para e-commerce?", "Blanco para las fichas y los marketplaces; un color de marca para portadas, banners y redes."),
  ("¿Por qué mis fotos de producto no venden?", "Las causas más comunes son color poco fiel, luz distinta entre fotos, fondos con distracciones y pocas tomas por producto."),
  ("¿Cuánto cuestan las fotos para una tienda en línea?", "En mi estudio, Q900 + IVA por 5 fotos, Q1,200 + IVA por 10 y Q1,500 + IVA por 15. Catálogos más grandes se cotizan por volumen."),
 ],
 related=["/fotografia-para-ecommerce/", "/articulos/cuanto-cuesta-la-fotografia-de-producto/", "/articulos/fondo-blanco-packshot-o-lifestyle/"],
 cats=[PROD, MODA, JOY],
 end=("Una tienda que se ve como una marca.", "Dime cuántos productos tienes y te digo cuántas fotos necesitas y cuánto cuestan."),
),

# 45 --------------------------------------------------------------------------
dict(path="/articulos/fotografia-hotelera/", kind="article", date=D,
 rooms=["food"],
 kicker="Artículo · Hoteles", about=["Fotografía hotelera", "Hoteles", "Guatemala"],
 h1="Fotografía hotelera: qué fotos necesita un hotel para llenarse",
 title="Fotografía hotelera: qué fotos necesita un hotel | Sebas Bregni",
 desc="Las fotos que necesita un hotel en Guatemala para su web, las plataformas de reserva y redes: habitaciones, vistas, comida, áreas comunes y experiencias.",
 lead="Quien reserva un hotel está comprando algo que todavía no ha vivido. Las fotos tienen que contarle cómo se va a sentir. Esta es la lista que uso para que no falte ninguna.",
 hero="mg-1381", card="mg-1584", hero_btn="Cotizar fotos para mi hotel",
 aside="Fotografía para hoteles y restaurantes, en locación.",
 sections=[
  dict(id="que-vende", h="Lo que de verdad vende un hotel", toc="Qué vende", blocks=[
   ("p", "Las plataformas de reserva ponen tu hotel al lado de otros veinte. El huésped pasa las fotos con el dedo y decide en segundos. No compara metros cuadrados: compara cómo se imagina despertando ahí."),
   ("quote", "Un huésped no reserva una habitación. Reserva la mañana que se imagina en ella."),
   ("p", "Por eso una buena sesión de hotel mezcla dos cosas: fotos honestas de los espacios, que eviten sorpresas al llegar, y fotos de momentos, que den ganas de llegar."),
  ]),
  dict(id="lista", h="La lista de fotos", toc="La lista", blocks=[
   ("steps", [("La llegada", "Fachada, entrada, recepción. La primera impresión."),
              ("Cada tipo de habitación", "Una toma general, la cama, el baño y la vista desde la ventana."),
              ("Las vistas", "El lago, el volcán, el jardín, la ciudad. Si el hotel tiene una, es la protagonista."),
              ("Áreas comunes", "Piscina, terraza, lobby, jardín, spa."),
              ("Comida y bebida", "El desayuno, los platos del restaurante, el bar."),
              ("Experiencias", "Lo que se hace ahí: una caminata, una clase de cocina, el huerto."),
              ("Detalles y equipo", "Texturas, artesanía local, las personas que reciben al huésped.")]),
   ("pair", "mg-1584", "mg-0786", "Un plato junto a la piscina y el servicio en el jardín: comida y lugar en una sola foto."),
   ("cta", "¿Tu hotel necesita fotos nuevas?", "Cuéntame cuántas habitaciones y áreas tienes y dónde está el hotel. Te armo la lista de tomas y la cotización.", "Cotizar mi hotel"),
  ]),
  dict(id="luz", h="La hora importa más que la cámara", toc="La luz y la hora", blocks=[
   ("p", "Una terraza a mediodía y la misma terraza a las siete de la mañana parecen dos hoteles distintos. Por eso una sesión de hotel se planifica por horario: las vistas y los exteriores con la luz suave de la mañana o de la tarde, los interiores cuando la luz de afuera no quema las ventanas, y el bar o el restaurante al anochecer."),
   ("img", "mg-1381", "Desayuno en una terraza frente al lago de Atitlán: la luz de la mañana hace el trabajo."),
   ("quote", "La misma terraza a mediodía y al amanecer son dos hoteles distintos."),
  ]),
  dict(id="comida", h="La comida del hotel también es una razón para ir", toc="La comida", blocks=[
   ("p", "Muchos huéspedes eligen un hotel por su restaurante o por su desayuno. Fotografiar la comida bien, con el lugar de fondo, cuenta las dos cosas a la vez. Y si el hotel tiene huerto o cocina con producto local, esa historia vale oro en redes."),
   ("pair", "mg-1788", "mg-1736", "Del huerto a la mesa: la cosecha y las manos que la recogen."),
   ("p", "Si te interesa esa parte, lo explico en " + REST + " y en " + a("/articulos/fotos-para-menu-de-restaurante/", "fotos para el menú de tu restaurante") + "."),
  ]),
  dict(id="como-trabajamos", h="Cómo se organiza la sesión", toc="La sesión", blocks=[
   ("list", ["Hacemos juntos la <strong>lista de tomas</strong> antes del día, con prioridad para lo que más vende.",
             "Se coordinan las <strong>habitaciones libres</strong> y los horarios de las áreas comunes.",
             "Las habitaciones se arreglan como para el mejor huésped: camas tendidas, cortinas, nada personal a la vista.",
             "La comida se fotografía con la cocina, en el mismo día o en otro si son muchos platos.",
             "Si quieres video para redes, se planifica junto con las fotos."]),
   ("p", "Las sesiones de hotel se cotizan a medida, según el número de espacios, los días de trabajo y si lleva video."),
   ("cta", "Planifiquemos tu sesión", "Mándame el nombre del hotel y las áreas que quieres fotografiar. Te respondo con una propuesta.", "Pedir propuesta"),
  ]),
 ],
 faq=[
  ("¿Qué fotos necesita un hotel?", "Llegada, cada tipo de habitación con su baño y su vista, áreas comunes, comida y bebida, experiencias y detalles. La vista principal del hotel, si la tiene, es la protagonista."),
  ("¿A qué hora se fotografía un hotel?", "Los exteriores y las vistas con la luz suave de la mañana o la tarde, los interiores cuando la luz de afuera no quema las ventanas, y el bar al anochecer."),
  ("¿Cuánto cuesta una sesión de fotos para un hotel?", "Se cotiza a medida según el número de espacios, los días de trabajo y si incluye comida o video."),
  ("¿Se puede hacer video en la misma sesión?", "Sí. Planificar fotos y video juntos aprovecha la misma luz y los mismos espacios."),
 ],
 related=["/fotografia-para-restaurantes/", "/articulos/fotos-para-menu-de-restaurante/", "/articulos/lugares-para-sesion-de-fotos-en-guatemala/"],
 cats=[FOOD, VID],
 end=("Que tu hotel se vea como se siente.", "Cuéntame dónde está y qué quieres mostrar. Te respondo con una lista de tomas y una cotización."),
),
]


# Enlaces a artículos que todavía no existen: se dejan como texto hasta que se publiquen,
# así nunca hay un 404. Cuando el artículo se agrega a ARTICLES, el enlace aparece solo.
def _unlink_missing():
    import re
    from seo_content import GUIDES
    others = []
    for mod, name in (("seo_content_servicios", "SERVICIOS"), ("seo_content_en", "EN")):
        try:
            others += getattr(__import__(mod), name)
        except (ImportError, AttributeError):
            pass
    known = {g["path"] for g in GUIDES + others + ARTICLES}
    pat = re.compile(r'<a href="(/articulos/[^"#]+)">(.*?)</a>')
    fix = lambda s: pat.sub(lambda m: m.group(0) if m.group(1) in known else m.group(2), s)

    def walk(x):
        if isinstance(x, str):
            return fix(x)
        if isinstance(x, tuple):
            return tuple(walk(y) for y in x)
        if isinstance(x, list):
            return [walk(y) for y in x]
        return x
    for g in ARTICLES:
        for s in g["sections"]:
            s["blocks"] = walk(s["blocks"])
        g["faq"] = walk(g.get("faq", []))


_unlink_missing()
