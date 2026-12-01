"""Artículos del blog (/articulos/<slug>/), tanda 2 en adelante. Plantilla: seo_guides.py.

Mismas reglas que seo_content.py (SEBAS-BREGNI-PROYECTO.md): nunca inventar clientes, cifras,
años ni testimonios. Sin precios publicados: todo se cotiza según el proyecto. Video, comida,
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
 desc="Qué hace subir o bajar el precio de una foto de producto en Guatemala: cantidad, material, fondo, retoque, modelo y uso. Cómo se cotiza en un estudio.",
 lead="Dos productos del mismo tamaño pueden costar distinto de fotografiar. Te explico qué mueve el precio, qué no debería moverlo y cómo lo cotizo en mi estudio.",
 hero="mg-1864", card="citizen-3", hero_btn="Cotizar mis productos",
 aside="Producto en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="punto-de-partida", h="El punto de partida", toc="Cómo cotizo", blocks=[
   ("p", "No publico precios, porque cada proyecto es distinto. En mi estudio la fotografía de producto se cobra por fotos finales y se cotiza según el proyecto. Estas son las tres cosas que más pesan:"),
   ("prices",),
   ("p", "Esa forma de cotizar cubre la gran mayoría de productos que llegan al estudio: latas, cosmética, accesorios, dispositivos, joyería, productos para mascotas. Lo que sigue explica por qué otros trabajos se salen de ese molde y cómo pensar el precio de cualquier fotógrafo, no solo el mío."),
  ]),
  dict(id="cantidad", h="La cantidad manda", toc="Cuántas fotos", blocks=[
   ("p", "El factor que más pesa es cuántas fotos terminadas necesitas. Montar la luz, probar el fondo y encontrar el ángulo toma casi lo mismo para una foto que para cinco. Por eso, mientras más fotos pides en la misma sesión, menos cuesta cada una."),
   ("p", "Un consejo práctico: antes de pedir cotización, cuenta. Cuántos productos, cuántas variantes de color y cuántas tomas de cada uno (frente, perfil, detalle). Con ese número cualquier fotógrafo te puede dar un precio cerrado."),
   ("quote", "La pregunta no es cuánto cuesta una foto. Es cuántas fotos necesitas de verdad."),
  ]),
  dict(id="material", h="El material del producto", toc="El material", blocks=[
   ("p", "Una caja de cartón mate se ilumina rápido. Un reloj con cristal curvo, una botella de vidrio o un anillo pulido no. En esos materiales, todo lo que hay alrededor se refleja: la cámara, las luces, el techo. Controlar eso es la mitad del oficio."),
   ("pair", "citizen-3", "g0a3455", "Cristal, metal y gotas: superficies que reflejan todo lo que las rodea."),
   ("p", "En el mercado vas a ver que la joyería y el vidrio suelen cotizarse más alto. Si quieres ver cómo se resuelve, lo explico en " + JOYA + "."),
  ]),
  dict(id="lo-que-suma", h="Lo que suma al presupuesto", toc="Lo que suma", blocks=[
   ("steps", [("Modelo o manos", "Una persona en la foto suma su tarifa y, a veces, maquillaje."),
              ("Locación", "Salir del estudio implica traslado y montaje de luz en otro lugar."),
              ("Estilismo y utilería", "Flores, telas, superficies o comida para armar un bodegón."),
              ("Retoque avanzado", "Componer varias tomas, cambiar fondos o limpiar a fondo un producto rayado."),
              ("Video", "Un reel del mismo producto se cotiza aparte.")]),
   ("p", "Hay cosas que en mi estudio van incluidas en la sesión: los cinco fondos disponibles (blanco, rojo, rosado, verde y celeste) y fotografiar el producto con una mascota. Cómo funciona lo de la mascota está en " + MASC + "."),
   ("cta", "¿Quieres un número para tus productos?", "Mándame la lista y una foto de celular de cada uno. Te respondo con cuántas fotos te conviene hacer y la cotización.", "Cotizar mis productos"),
  ]),
  dict(id="uso", h="Dónde va a vivir la foto", toc="El uso", blocks=[
   ("p", "Una foto para la ficha de una tienda en línea y una foto para una valla en carretera no se trabajan igual. La segunda pide más resolución, más cuidado en cada borde y a veces más tomas para elegir. Cuando el uso es grande, lo normal es que la cotización lo refleje."),
   ("img", "mg-1991", "Producto sobre fondo de color, pensado para campaña y redes."),
   ("quote", "Una foto que trabaja un año en tu tienda se paga sola muchas veces."),
  ]),
  dict(id="comparar", h="Cómo comparar precios sin equivocarte", toc="Comparar", blocks=[
   ("list", ["Compara <strong>precio por foto final</strong>, no por hora ni por sesión.",
             "Pregunta qué <strong>retoque</strong> incluye cada foto.",
             "Revisa cuántas <strong>rondas de cambios</strong> hay. En mi caso, dos incluidas y las extra se cotizan aparte.",
             "Confirma el <strong>formato de entrega</strong>: yo entrego JPG en alta resolución por Google Drive, sin RAW.",
             "Mira si el precio <strong>incluye IVA</strong>. Que la cotización lo diga claro evita sorpresas al pagar."]),
   ("p", "Si quieres una visión más amplia del mercado, la tienes en " + a("/articulos/cuanto-cuesta-un-fotografo-en-guatemala/", "cuánto cuesta un fotógrafo en Guatemala") + ". Y si todavía estás eligiendo con quién trabajar, en " + a("/articulos/como-elegir-fotografo-de-producto/", "cómo elegir fotógrafo de producto") + "."),
  ]),
 ],
 faq=[
  ("¿Cuánto cuesta una foto de producto en Guatemala?", "En mi estudio se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son."),
  ("¿Por qué la fotografía de joyería suele costar más?", "Porque el metal, las piedras y el cristal reflejan todo lo que los rodea y piden más tiempo de luz y de retoque. Por eso conviene mandar una foto de celular del producto al pedir cotización."),
  ("¿Puedo usar varios fondos?", "Sí. Hay cinco fondos (blanco, rojo, rosado, verde y celeste) y se pueden combinar en la misma sesión."),
  ("¿Qué no incluye el precio de la sesión de producto?", "Archivos RAW, rondas de cambios después de la segunda (se cotizan aparte), modelo, locación y video. Esos se cotizan a medida."),
 ],
 related=["/fotografia-de-producto/precios/", "/articulos/que-es-la-fotografia-de-producto/", "/articulos/fotos-para-tienda-en-linea/"],
 cats=[PROD, JOY, PETS],
 end=("Una cotización clara para tus productos.", "Dime qué vendes y cuántas fotos necesitas. Te respondo con la cotización y la fecha."),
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
 related=["/video-de-producto/", "/articulos/como-hacer-un-video-comercial-de-producto/", "/video-para-redes-sociales/"],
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
   ("p", "Si lo que vendes son productos empacados (salsas, café, panadería, conservas) que pueden venir al estudio, entonces aplican las sesiones de producto en estudio, que se cotizan según el proyecto. Están en " + PPROD + "."),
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
  ("¿Cuánto cuestan las fotos para el menú de un restaurante?", "Depende del número de platos, de cuántas tomas lleva cada uno y de si se fotografía el lugar o se graba video. Las sesiones en restaurante se cotizan a medida; los productos empacados en estudio se cotizan según el proyecto."),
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
 aside="Fotos de producto para tu tienda, con cotización según tu catálogo.",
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
   ("p", "Una regla sencilla: multiplica tus productos por las tomas que necesitas de cada uno. Diez productos con tres tomas son treinta fotos. Con ese número te armo la cotización. Esto es lo que la define:"),
   ("prices",),
   ("p", "Catálogos más grandes se cotizan por volumen. Todo lo que hago para tiendas está en " + ECOM + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuántas fotos necesita cada producto en una tienda en línea?", "Entre tres y cinco: la principal sobre fondo limpio, uno o dos ángulos, un detalle y, si el tamaño no es obvio, una foto de escala o en uso."),
  ("¿Qué fondo es mejor para e-commerce?", "Blanco para las fichas y los marketplaces; un color de marca para portadas, banners y redes."),
  ("¿Por qué mis fotos de producto no venden?", "Las causas más comunes son color poco fiel, luz distinta entre fotos, fondos con distracciones y pocas tomas por producto."),
  ("¿Cuánto cuestan las fotos para una tienda en línea?", "En mi estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son. Catálogos más grandes se cotizan por volumen."),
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
   ("p", "Las sesiones de hotel se cotizan a medida, según el número de espacios, los días de trabajo y si lleva video. El servicio completo está en " + a("/fotografia-de-hoteles/", "fotografía de hoteles") + "."),
   ("cta", "Planifiquemos tu sesión", "Mándame el nombre del hotel y las áreas que quieres fotografiar. Te respondo con una propuesta.", "Pedir propuesta"),
  ]),
 ],
 faq=[
  ("¿Qué fotos necesita un hotel?", "Llegada, cada tipo de habitación con su baño y su vista, áreas comunes, comida y bebida, experiencias y detalles. La vista principal del hotel, si la tiene, es la protagonista."),
  ("¿A qué hora se fotografía un hotel?", "Los exteriores y las vistas con la luz suave de la mañana o la tarde, los interiores cuando la luz de afuera no quema las ventanas, y el bar al anochecer."),
  ("¿Cuánto cuesta una sesión de fotos para un hotel?", "Se cotiza a medida según el número de espacios, los días de trabajo y si incluye comida o video."),
  ("¿Se puede hacer video en la misma sesión?", "Sí. Planificar fotos y video juntos aprovecha la misma luz y los mismos espacios."),
 ],
 related=["/fotografia-de-hoteles/", "/articulos/fotos-para-menu-de-restaurante/", "/articulos/lugares-para-sesion-de-fotos-en-guatemala/"],
 cats=[FOOD, VID],
 end=("Que tu hotel se vea como se siente.", "Cuéntame dónde está y qué quieres mostrar. Te respondo con una lista de tomas y una cotización."),
),
# 46 --------------------------------------------------------------------------
dict(path="/articulos/sesion-de-producto-en-estudio-paso-a-paso/", kind="article", date=D,
 rooms=["objects", "animals"],
 kicker="Artículo · El proceso", about=["Fotografía de producto", "Sesión en estudio"],
 h1="Qué incluye una sesión de producto en estudio, paso a paso",
 title="Qué incluye una sesión de producto en estudio, paso a paso",
 desc="Cómo es una sesión de fotografía de producto en estudio, de la cotización a la entrega: anticipo, preparación, fondos, luz, selección, retoque y entrega.",
 lead="Si nunca has hecho fotos de producto con un profesional, es normal no saber qué esperar. Así es una sesión en mi estudio, desde el primer mensaje hasta que las fotos están en tu Drive.",
 hero="mg-1965", card="g0a3428", hero_btn="Reservar mi sesión",
 aside="Sesión de producto, con cotización según tu proyecto.",
 sections=[
  dict(id="antes", h="Antes: cotización y fecha", toc="Antes de la sesión", blocks=[
   ("steps", [("Me escribes", "Por el " + CONTACT + " o por Instagram. Lo único indispensable: qué producto es y cuántas fotos finales necesitas."),
              ("Te mando la cotización", "Con el paquete (5, 10 o 15 fotos), lo que incluye y las condiciones por escrito."),
              ("Apartas la fecha", "Con el 50% de anticipo. El resto se liquida según lo acordado en la cotización.")]),
   ("p", "La cotización viene con los términos y condiciones del estudio: reservación, cambios de fecha, cancelaciones, derechos de autor y uso en portafolio, entre otros. Vale la pena leerlos antes de pagar el anticipo; para eso están."),
   ("quote", "Una buena sesión empieza antes de encender una luz: con un número claro de fotos."),
  ]),
  dict(id="preparar", h="Cómo preparar tus productos", toc="Preparación", blocks=[
   ("list", ["<strong>Limpios y sin etiquetas de precio.</strong> Lo que la cámara ve, hay que retocarlo después.",
             "<strong>Más de una unidad</strong> si puedes: si una tiene un golpe, se usa la otra.",
             "<strong>Las variantes que quieres fotografiar</strong>, separadas y con su nombre.",
             "<strong>Referencias</strong>: fotos que te gusten, de tu marca o de otras. Ayudan mucho.",
             "<strong>El uso de cada foto</strong>: tienda, redes, anuncio, empaque. Cambia el encuadre."]),
   ("p", "Si la sesión es con tu mascota, avísame su carácter: si es tranquila, si le gustan los premios, si se pone nerviosa con gente nueva. El manejo básico va incluido, y conocerla antes ayuda. Lo explico en " + MASC + "."),
  ]),
  dict(id="durante", h="Durante: fondo, luz y pruebas", toc="El día de la sesión", blocks=[
   ("p", "Primero se elige el fondo. En el estudio hay cinco: blanco, rojo, rosado, verde y celeste. Cambiar entre ellos no tiene costo. Después armo la luz para el material del producto: suave y amplia para lo mate, controlada y con recortes para lo que brilla."),
   ("pair", "mg-1864", "mg-1991", "El mismo tipo de producto en dos fondos: cada versión es una foto final distinta."),
   ("p", "Hago tomas de prueba, ajusto y, cuando el primer producto se ve bien, los siguientes se fotografían con la misma luz. Así toda la serie queda consistente."),
   ("cta", "¿Ya tienes los productos listos?", "Escríbeme cuántos son y qué fondo te gusta. Te confirmo la fecha.", "Reservar fecha"),
  ]),
  dict(id="despues", h="Después: selección, retoque y entrega", toc="Después", blocks=[
   ("steps", [("Selección", "Eliges las fotos finales según tu paquete."),
              ("Retoque de color", "Cada foto entregada lleva su retoque de color."),
              ("Entrega por Google Drive", "JPG en alta resolución. No se entregan archivos RAW."),
              ("Rondas de cambios", "Dos rondas incluidas para ajustar lo que haga falta. Desde la tercera, cada ronda se cotiza aparte.")]),
   ("img", "g0a3428", "Foto final sobre fondo blanco, lista para una tienda en línea."),
   ("quote", "Pagas por fotos terminadas, listas para usar. No por horas en el estudio."),
  ]),
  dict(id="precio", h="Lo que cuesta", blocks=[
   ("prices",),
   ("p", "Todo el detalle de precios está en " + PPROD + ". Y si estás comparando opciones, te puede servir " + a("/articulos/como-elegir-fotografo-de-producto/", "cómo elegir fotógrafo de producto") + "."),
  ]),
 ],
 faq=[
  ("¿Qué incluye una sesión de fotos de producto?", "En mi estudio: producto en estudio, producto con mascota, retoque de color, manejo básico de la mascota y entrega por Google Drive en JPG de alta resolución. Hay cinco fondos para elegir."),
  ("¿Cómo se reserva una sesión de producto?", "Con el 50% de anticipo después de aprobar la cotización."),
  ("¿Cuántos cambios puedo pedir?", "Dos rondas de cambios van incluidas. Desde la tercera, cada ronda se cotiza aparte."),
  ("¿Entregas los archivos RAW?", "No. Se entregan JPG en alta resolución con el color ya trabajado."),
  ("¿Cómo preparo mis productos para la sesión?", "Limpios, sin etiquetas de precio, con una unidad extra si es posible y con una lista de las variantes y del uso de cada foto."),
 ],
 related=["/fotografia-de-producto/precios/", "/articulos/cuanto-cuesta-la-fotografia-de-producto/", "/fotografia-de-producto/con-mascotas/"],
 cats=[PROD, PETS],
 end=("Tu sesión, sin sorpresas.", "Mándame el producto y el número de fotos. Te respondo con cotización y fecha."),
),

# 47 --------------------------------------------------------------------------
dict(path="/articulos/derechos-de-uso-de-fotos-comerciales/", kind="article", date=D,
 rooms=["objects", "people"],
 kicker="Artículo · Derechos", about=["Derechos de autor", "Fotografía comercial", "Licencias de uso"],
 h1="Derechos de uso de fotos comerciales: lo que tu marca debe saber",
 title="Derechos de uso de fotos comerciales en Guatemala | Sebas Bregni",
 desc="Quién es dueño de una foto comercial, qué significa una licencia de uso, qué conviene dejar por escrito y qué pasa con modelos y portafolio. Guía para marcas.",
 lead="Pagaste las fotos, pero ¿puedes usarlas en una valla, en un empaque o venderlas a otro? La respuesta está en los derechos de uso. Esto es lo que conviene entender antes de firmar.",
 hero="g0a7646", card="mg-1991", hero_btn="Pedir cotización",
 aside="Las condiciones de uso quedan por escrito en cada cotización.",
 sections=[
  dict(id="autor", h="El fotógrafo es el autor", toc="Quién es el autor", blocks=[
   ("p", "En Guatemala, como en casi todo el mundo, quien toma la foto es su autor. La ley que lo regula es la <strong>Ley de Derecho de Autor y Derechos Conexos</strong> (Decreto 33-98). Lo que una marca recibe al pagar una sesión, normalmente, no es la foto en sí, sino el permiso para usarla: una licencia."),
   ("p", "Esto no es asesoría legal. Es una explicación práctica para que sepas qué preguntar. Si tu proyecto es grande o el uso es delicado, consulta a un abogado."),
   ("quote", "Al pagar una sesión no compras la foto. Compras el derecho a usarla, y conviene saber hasta dónde llega."),
  ]),
  dict(id="licencia", h="Qué define una licencia de uso", toc="La licencia", blocks=[
   ("steps", [("Dónde", "Redes, web, tienda en línea, impresos, empaque, vallas, televisión."),
              ("Por cuánto tiempo", "Indefinido, un año, la duración de una campaña."),
              ("En qué territorio", "Guatemala, la región, todo el mundo."),
              ("Con exclusividad o no", "Si el fotógrafo puede o no licenciar la misma foto a otra empresa."),
              ("Si se puede modificar", "Recortar, poner texto encima o componerla con otras imágenes.")]),
   ("p", "Para la mayoría de marcas que hacen fotos de producto para su tienda y sus redes, nada de esto es un problema. Donde sí importa es en campañas grandes, empaques y medios pagados."),
   ("cta", "¿Vas a usar las fotos en algo grande?", "Cuéntame dónde se van a publicar y lo dejamos claro en la cotización desde el principio.", "Hablar del uso"),
  ]),
  dict(id="por-escrito", h="Qué dejar por escrito", toc="Por escrito", blocks=[
   ("list", ["Qué fotos se entregan y en qué formato. En mi caso, JPG en alta resolución, sin RAW.",
             "Para qué medios y por cuánto tiempo se pueden usar.",
             "Si el fotógrafo puede mostrarlas en su portafolio y redes, y desde cuándo.",
             "Quién gestiona las autorizaciones de modelos o lugares.",
             "Qué pasa si después quieres ampliar el uso."]),
   ("p", "Mis términos y condiciones tienen secciones de derechos de autor y de uso en portafolio. Vienen con cada cotización, y cualquier duda se resuelve antes de la sesión, no después."),
   ("img", "mg-1991", "Una foto de producto pensada para campaña: el uso se define antes de disparar."),
  ]),
  dict(id="personas", h="Modelos, lugares y marcas de terceros", toc="Modelos y lugares", blocks=[
   ("p", "Si en la foto sale una persona, se necesita su autorización para usar su imagen con fines comerciales. Lo mismo pasa a veces con lugares privados y con obras o marcas de otros que aparecen en el encuadre. Es mejor resolverlo antes de la sesión que descubrirlo cuando el anuncio ya está aprobado."),
   ("pair", "g0a5085", "mg-6547", "Moda con modelo: la autorización de imagen es parte de la producción."),
  ]),
  dict(id="portafolio", h="El portafolio del fotógrafo", toc="Portafolio", blocks=[
   ("p", "Casi todos los fotógrafos piden poder mostrar su trabajo. Si tu lanzamiento es confidencial, dilo desde el inicio: se puede acordar una fecha a partir de la cual las fotos pueden publicarse, o que no se publiquen. Lo importante es que quede escrito."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
   ("p", "Si estás comparando cotizaciones, revisa también estos puntos. Lo explico en " + a("/articulos/cuanto-cuesta-un-fotografo-en-guatemala/", "cuánto cuesta un fotógrafo en Guatemala") + "."),
  ]),
 ],
 faq=[
  ("¿Quién es el dueño de una foto comercial?", "El autor es el fotógrafo. La marca, normalmente, recibe una licencia de uso que define dónde, cuánto tiempo y cómo puede usar las fotos."),
  ("¿Qué ley regula el derecho de autor en Guatemala?", "La Ley de Derecho de Autor y Derechos Conexos, Decreto 33-98 del Congreso de la República."),
  ("¿Puedo usar las fotos en una valla o en un empaque?", "Depende de lo acordado. Si vas a usarlas en medios grandes, conviene dejarlo por escrito en la cotización."),
  ("¿El fotógrafo puede publicar mis fotos en su portafolio?", "Es común, y se define en los términos. Si tu proyecto es confidencial, se acuerda una fecha o que no se publiquen."),
 ],
 related=["/articulos/agencia-o-fotografo-directo/", "/articulos/cuanto-cuesta-un-fotografo-en-guatemala/", "/fotografia-publicitaria/"],
 cats=[PROD, MODA],
 end=("Reglas claras desde el primer mensaje.", "Cuéntame dónde vas a usar las fotos y lo dejamos escrito en la cotización."),
),

# 48 --------------------------------------------------------------------------
dict(path="/articulos/agencia-o-fotografo-directo/", kind="article", date=D,
 rooms=["objects", "people"],
 kicker="Artículo · Contratación", about=["Fotografía publicitaria", "Agencias de publicidad"],
 h1="Agencia o fotógrafo directo: qué le conviene a tu marca",
 title="Agencia o fotógrafo directo: qué le conviene a tu marca",
 desc="Cuándo conviene contratar una agencia de publicidad y cuándo ir directo con un fotógrafo para tus fotos de producto, campaña o redes. Ventajas de cada camino.",
 lead="Trabajo con agencias y con marcas directas, así que veo los dos lados. Ninguno es mejor siempre. Depende de lo que tu marca ya tiene resuelto y de lo que le falta.",
 hero="g0a7646", card="triumph-34", hero_btn="Hablar de mi proyecto",
 aside="Trabajo con marcas directas y con agencias.",
 sections=[
  dict(id="que-hace-cada-uno", h="Qué hace cada uno", toc="Qué hace cada uno", blocks=[
   ("p", "Una <strong>agencia</strong> piensa la estrategia, el concepto y los mensajes, coordina a varios proveedores (fotógrafo, productora, diseño, medios) y responde por el resultado completo. Un <strong>fotógrafo</strong> resuelve la imagen: la luz, la toma, el color, la entrega."),
   ("p", "Cuando una agencia hace fotos, casi siempre contrata a un fotógrafo. La pregunta real es si necesitas a alguien en medio."),
  ]),
  dict(id="agencia", h="Cuándo conviene una agencia", toc="Cuándo agencia", blocks=[
   ("list", ["Tu marca <strong>no tiene concepto</strong> ni línea gráfica definida.",
             "Necesitas una <strong>campaña completa</strong>: fotos, video, textos, diseño y pauta.",
             "No tienes a nadie en tu equipo que coordine proveedores.",
             "Vas a salir en <strong>medios grandes</strong> y necesitas a alguien que responda por todo."]),
   ("p", "Cuando una agencia me contrata, trabajo con su arte y su brief. Mi parte es que la luz haga posible la idea."),
   ("quote", "La agencia piensa la idea. El fotógrafo la vuelve luz. A veces necesitas a los dos."),
  ]),
  dict(id="directo", h="Cuándo conviene ir directo", toc="Cuándo directo", blocks=[
   ("list", ["Ya tienes <strong>identidad de marca</strong> y sabes qué quieres mostrar.",
             "Necesitas <strong>fotos de producto</strong> para tu tienda, catálogo o redes.",
             "Quieres hablar con quien toma las fotos, sin intermediarios.",
             "El presupuesto es para la imagen, no para la gestión."]),
   ("p", "En estos casos, ir directo suele ser más rápido y más claro. Por ejemplo, en una sesión de producto en mi estudio te mando una cotización clara según el número de fotos y productos."),
   ("pair", "g0a3428", "mg-1864", "Producto en estudio: un trabajo que una marca puede resolver directo con el fotógrafo."),
   ("cta", "¿Tu marca ya sabe lo que quiere?", "Entonces podemos hablar directo. Cuéntame el producto y el número de fotos.", "Cotizar directo"),
  ]),
  dict(id="hibrido", h="El camino mixto", toc="El camino mixto", blocks=[
   ("p", "Muchas marcas usan las dos cosas: una agencia para la campaña grande del año y un fotógrafo directo para el contenido del día a día, los productos nuevos y la tienda en línea. Lo importante es que la luz y el estilo se mantengan, para que todo parezca de la misma marca."),
   ("img", "triumph-34", "Una sola idea de luz, aplicada a toda la campaña."),
  ]),
  dict(id="preguntas", h="Preguntas para decidir", toc="Para decidir", blocks=[
   ("steps", [("¿Tengo concepto o lo necesito?", "Si lo necesitas, agencia."),
              ("¿Cuántas piezas y de qué tipo?", "Solo fotos: fotógrafo. Fotos, video, diseño y pauta: probablemente agencia."),
              ("¿Quién coordina?", "Si nadie en tu equipo puede, la agencia lo hace por ti."),
              ("¿Dónde va el presupuesto?", "En la imagen o en la gestión de todo el proyecto.")]),
   ("p", "Si eliges fotógrafo, te sirve " + a("/articulos/como-elegir-fotografo-de-producto/", "cómo elegir fotógrafo de producto") + ". Y para entender qué cubre una campaña, " + PUB + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Es más barato contratar un fotógrafo directo que una agencia?", "Generalmente, porque pagas solo la imagen y no la gestión. Pero si necesitas concepto, coordinación y pauta, la agencia aporta trabajo que el fotógrafo no hace."),
  ("¿Trabajas con agencias de publicidad?", "Sí. Trabajo con agencias siguiendo su brief y con marcas directas."),
  ("¿Puedo contratar fotógrafo directo si ya tengo agencia?", "Sí. Muchas marcas usan agencia para campañas grandes y fotógrafo directo para producto y contenido continuo."),
 ],
 related=["/fotografia-publicitaria/", "/articulos/como-elegir-fotografo-de-producto/", "/articulos/derechos-de-uso-de-fotos-comerciales/"],
 cats=[PROD, MODA, VID],
 end=("Directo, con la persona que toma las fotos.", "Escríbeme lo que necesitas. Si te conviene más una agencia, también te lo digo."),
),

# 49 --------------------------------------------------------------------------
dict(path="/articulos/fondo-blanco-packshot-o-lifestyle/", kind="article", date=D,
 rooms=["objects", "jewelry"],
 kicker="Artículo · Guía", about=["Fotografía de producto", "Packshot", "Fotografía lifestyle"],
 h1="Fondo blanco, packshot y foto lifestyle: cuál necesita tu producto",
 title="Fondo blanco, packshot o lifestyle: cuál necesita tu producto",
 desc="Diferencias entre fondo blanco, packshot, fondo de color, bodegón y foto lifestyle, para qué sirve cada una y cómo combinarlas en tu tienda y tus redes.",
 lead="Son nombres que se usan mezclados y no significan lo mismo. Te explico cada uno con fotos reales y cuál te conviene según dónde vendes.",
 hero="g0a3428", card="mg-6168", hero_btn="Cotizar mis fotos",
 aside="Cinco fondos en estudio: blanco, rojo, rosado, verde y celeste.",
 sections=[
  dict(id="packshot", h="Packshot y fondo blanco", toc="Packshot", blocks=[
   ("p", "Un <strong>packshot</strong> es la foto del producto solo, completo, bien iluminado y sin distracciones. Casi siempre sobre fondo blanco, aunque no necesariamente. Es la foto de la ficha de producto, del catálogo y de los marketplaces."),
   ("img", "g0a3428", "Packshot sobre fondo blanco: el producto completo y nada más."),
   ("p", "Su trabajo es informar: qué es, cómo es, de qué color. Por eso tiene que ser fiel y consistente con el resto del catálogo."),
  ]),
  dict(id="color", h="Fondo de color", toc="Fondo de color", blocks=[
   ("p", "La misma lógica que el packshot, pero el fondo aporta carácter. Un color propio hace que las fotos de una marca se reconozcan en el feed sin leer el nombre. Funciona muy bien para portadas, banners, anuncios y lanzamientos."),
   ("pair", "mg-1864", "mg-1965", "Fondo azul y fondo verde: el color también comunica."),
   ("p", "En mi estudio hay cinco fondos: blanco, rojo, rosado, verde y celeste. Cambiar entre ellos no cuesta extra."),
  ]),
  dict(id="bodegon", h="Bodegón o still life", toc="Bodegón", blocks=[
   ("p", "El producto dentro de una composición: flores, telas, piedras, madera, agua. Cuenta una historia y crea ambiente, sin necesidad de una persona. Es muy usado en joyería, cosmética, perfumes y decoración."),
   ("pair", "mg-6168", "g0a0187", "Bodegón con flores y joyería sobre ave del paraíso."),
   ("quote", "El packshot informa. El bodegón seduce. Una tienda necesita las dos cosas."),
  ]),
  dict(id="lifestyle", h="Lifestyle o en uso", toc="Lifestyle", blocks=[
   ("p", "El producto en la vida real: puesto en una persona, en una mesa servida, en una mascota, en un lugar. Muestra la escala y despierta el deseo, porque el cliente se imagina usándolo."),
   ("pair", "g0a4974", "g0a8317", "Un bolso en la mano y un arnés puesto en el perro."),
   ("cta", "¿No sabes cuál necesitas?", "Dime dónde vendes y qué producto es. Te propongo la mezcla de tomas.", "Pedir recomendación"),
  ]),
  dict(id="combinar", h="Cómo combinarlas", toc="La mezcla ideal", blocks=[
   ("steps", [("Tienda en línea y marketplace", "Packshot en blanco como foto principal, más ángulos y detalle."),
              ("Redes sociales", "Fondo de color, bodegón y lifestyle. Lo que detiene el dedo."),
              ("Anuncios", "Fondo de color o lifestyle, con espacio para el texto."),
              ("Catálogo impreso", "Packshot consistente y algunos bodegones para abrir secciones.")]),
   ("p", "En una sesión de quince fotos, por ejemplo, puedes repartir: diez packshots y cinco de color o bodegón. De qué depende el precio, en " + PPROD + ". Si vendes en línea, mira también " + a("/articulos/fotos-para-tienda-en-linea/", "fotos para tienda en línea que venden") + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Qué es un packshot?", "Es la foto del producto solo, completo y sin distracciones, casi siempre sobre fondo blanco. Se usa en fichas de producto, catálogos y marketplaces."),
  ("¿Qué es la fotografía lifestyle de producto?", "Es el producto en uso o en su contexto: en una persona, en una mesa, en un lugar. Muestra escala y genera deseo."),
  ("¿Fondo blanco o de color para mi tienda?", "Blanco para las fichas y los marketplaces; color para portadas, banners y redes."),
  ("¿Qué es un bodegón en fotografía de producto?", "Una composición del producto con otros objetos, flores o texturas que crea ambiente sin necesidad de una persona."),
 ],
 related=["/fotografia-de-producto/fondo-blanco/", "/articulos/fotos-para-tienda-en-linea/", "/fotografia-still-life/"],
 cats=[PROD, JOY, PETS],
 end=("La foto correcta para cada lugar.", "Cuéntame dónde vendes. Te digo qué mezcla de fotos necesitas y cuánto cuesta."),
),

# 50 --------------------------------------------------------------------------
dict(path="/articulos/como-se-fotografia-la-joyeria/", kind="article", date=D,
 rooms=["jewelry"],
 kicker="Artículo · Joyería", about=["Fotografía de joyería", "Técnica fotográfica"],
 h1="Cómo se fotografía la joyería",
 title="Cómo se fotografía la joyería: luz, reflejos y macro",
 desc="Cómo se fotografían anillos, aretes, pulseras y relojes: control de reflejos, macro, limpieza, piedras que brillan, bodegón y joyería en modelo.",
 lead="La joyería es de lo más difícil de fotografiar: es pequeña, brilla y refleja todo lo que tiene alrededor. Así se resuelve, desde la limpieza de la pieza hasta la foto en modelo.",
 hero="g0a0177", card="g0a0187", hero_btn="Cotizar fotos de joyería",
 aside="Joyería y relojes en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="por-que-es-dificil", h="Por qué es tan difícil", toc="La dificultad", blocks=[
   ("p", "Un anillo de oro pulido funciona como un espejo curvo: refleja la cámara, las luces, el techo y a quien está detrás. Una piedra devuelve la luz en todas direcciones. Y todo pasa a una escala donde una huella digital o una mota de polvo se ven enormes."),
   ("quote", "En joyería no se fotografía el metal. Se fotografía lo que el metal refleja."),
  ]),
  dict(id="limpieza", h="Todo empieza con la limpieza", toc="Limpieza", blocks=[
   ("p", "Antes de encender una luz, la pieza se limpia y se manipula con guantes. A la escala de un macro, cada huella y cada pelusa aparecen, y quitarlas después en el retoque toma más tiempo que evitarlas."),
   ("p", "Si vas a traer tus piezas, tráelas en su empaque y sin etiquetas pegadas. Si tienes más de una unidad del mismo modelo, mejor: se elige la que está en mejor estado."),
  ]),
  dict(id="reflejos", h="Controlar los reflejos", toc="Los reflejos", blocks=[
   ("p", "El metal se dibuja con superficies: grandes fuentes de luz suave que, al reflejarse, le dan al oro o a la plata un brillo limpio y continuo. Donde hace falta definición, se usan tarjetas negras para meter líneas oscuras en los bordes. Así el metal se lee como metal y no como una mancha blanca."),
   ("pair", "citizen-3", "g0a0005", "La esfera de un reloj: cada reflejo está decidido."),
   ("p", "Las piedras piden lo contrario: puntos de luz pequeños y duros que las hagan destellar. Una buena foto de joyería combina las dos cosas en la misma toma."),
   ("cta", "¿Tienes una joyería o una marca de relojes?", "Mándame qué piezas quieres fotografiar y para qué. Te propongo fondo y luz.", "Cotizar mi joyería"),
  ]),
  dict(id="macro", h="Macro y nitidez", toc="Macro", blocks=[
   ("p", "De cerca, la zona nítida es muy delgada. Para que un anillo completo se vea enfocado de adelante hacia atrás, una técnica habitual es tomar varias fotos con el enfoque en distintos puntos y unirlas (apilado de enfoque). Otras veces se busca lo contrario: un detalle nítido y todo lo demás suave."),
   ("img", "g0a0005", "Esfera de un cronógrafo en macro: el detalle que vende."),
  ]),
  dict(id="bodegon-y-modelo", h="Bodegón y modelo", toc="Bodegón y modelo", blocks=[
   ("p", "La foto de catálogo muestra la pieza sola. Pero la joyería se vende por lo que hace sentir, y para eso sirven el bodegón (flores, telas, piedras) y la pieza puesta. En modelo se ve la escala real: qué tan grande es un arete junto al rostro o cómo cae una pulsera."),
   ("pair", "g0a0187", "g0a3513b", "Joyería sobre ave del paraíso y un arete en modelo."),
   ("img", "0g0a3431", "Anillo en un estuche de madera junto a rosas blancas."),
   ("quote", "La pieza sola dice cómo es. Puesta, dice cómo se siente."),
  ]),
  dict(id="precio", h="Cuánto cuesta", blocks=[
   ("prices",),
   ("p", "En mi estudio la joyería entra en los mismos paquetes que cualquier producto. Si la campaña lleva modelo o locación, se cotiza a medida. Más fotos de joyería y relojes en " + JOYA + "."),
  ]),
 ],
 faq=[
  ("¿Cómo se fotografía la joyería?", "Con la pieza limpia, luz suave y grande para el metal, puntos de luz para las piedras, tarjetas negras para definir los bordes y lente macro para el detalle."),
  ("¿Por qué las fotos de joyería salen con reflejos feos?", "Porque el metal pulido refleja todo lo que lo rodea. La solución es controlar qué se refleja: superficies de luz y tarjetas negras."),
  ("¿Qué es el apilado de enfoque?", "Unir varias fotos enfocadas en distintos puntos para que la pieza completa se vea nítida. Es una técnica común en joyería y macro."),
  ("¿Cuánto cuesta fotografiar joyería en Guatemala?", "En mi estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son. Campañas con modelo se cotizan a medida."),
 ],
 related=["/articulos/por-que-cuesta-fotografiar-relojes/", "/articulos/campana-dia-de-la-madre/", "/fotografia-de-relojes/"],
 cats=[JOY, PROD, MODA],
 end=("Que cada pieza brille como es.", "Cuéntame qué piezas tienes y para cuándo. Te respondo con fondo, luz y fecha."),
),

# 51 --------------------------------------------------------------------------
dict(path="/articulos/que-es-la-fotografia-gastronomica/", kind="article", date=D,
 rooms=["food"],
 kicker="Artículo · Gastronomía", about=["Fotografía gastronómica", "Fotografía de comida"],
 h1="Qué es la fotografía gastronómica y qué tipos existen",
 title="Qué es la fotografía gastronómica y qué tipos existen",
 desc="Qué es la fotografía gastronómica, sus tipos (menú, cenital, detalle, acción, ambiente, del origen) y para qué sirve cada una en restaurantes, hoteles y marcas.",
 lead="Es fotografiar comida para que alguien quiera probarla. Suena simple, pero tiene varios estilos y cada uno hace un trabajo distinto. Aquí van, con fotos de sesiones reales.",
 hero="g0a7916", card="mg-1456", hero_btn="Cotizar fotos de comida",
 aside="Fotografía de comida para restaurantes, hoteles y marcas.",
 sections=[
  dict(id="definicion", h="Una definición corta", toc="Qué es", blocks=[
   ("p", "La fotografía gastronómica es la que se hace para mostrar comida y bebida con un fin: llenar un menú, abrir el apetito en redes, vender un producto en el supermercado o contar la historia de una cocina. Lo que la distingue de una foto cualquiera de un plato es que todo está decidido: la luz, el ángulo, el orden de los ingredientes, el momento."),
   ("quote", "Una foto de comida funciona cuando casi se puede oler."),
  ]),
  dict(id="tipos", h="Los tipos más usados", toc="Tipos", blocks=[
   ("steps", [("De menú", "El plato completo, limpio y reconocible. Para la carta y las apps de delivery."),
              ("Cenital", "Desde arriba. Ideal para pizzas, mesas compartidas y platos planos."),
              ("Detalle o macro", "La miga, el brillo de la salsa, la textura. Lo que da hambre."),
              ("De acción", "Algo pasa: la salsa cae, el queso se estira, unas manos amasan."),
              ("De ambiente", "El plato en su lugar: la mesa, la terraza, la vista."),
              ("Del origen", "El huerto, la cosecha, el productor. La historia detrás del plato.")]),
   ("pair", "g0a8036", "mg-1456", "Cenital y primer plano: dos maneras de mostrar un plato."),
  ]),
  dict(id="accion", h="La comida en movimiento", toc="Acción", blocks=[
   ("p", "Las fotos de acción son las que más se detienen en redes, porque el ojo busca lo que se mueve. Pero piden preparación: la luz lista, la cámara fija y varios intentos. Un chorro de salsa dura un segundo."),
   ("pair", "mg-0993", "g0a7942", "Chocolate que cae y harina en el aire."),
   ("cta", "¿Quieres fotos de comida con vida?", "Cuéntame qué cocinas y dónde. Armamos una lista de tomas que incluya detalle, acción y ambiente.", "Cotizar mi sesión"),
  ]),
  dict(id="origen", h="Del huerto a la mesa", toc="El origen", blocks=[
   ("p", "Cada vez más restaurantes y hoteles cuentan de dónde viene lo que sirven. Una foto del huerto, de las manos cosechando o del cocinero con la canasta dice más sobre la calidad que cualquier adjetivo en el menú."),
   ("pair", "mg-1788", "mg-1736", "El cocinero con la cosecha y las manos en la tierra."),
   ("quote", "Un plato cuenta lo que es. El huerto cuenta por qué es así."),
  ]),
  dict(id="para-quien", h="Para quién es", toc="Para quién", blocks=[
   ("list", ["<strong>Restaurantes</strong>: menú, delivery, redes y Google. Lo explico en " + REST + ".",
             "<strong>Hoteles</strong>: desayunos, restaurante, bar. Más en " + a("/articulos/fotografia-hotelera/", "fotografía hotelera") + ".",
             "<strong>Marcas de alimentos y bebidas</strong>: empaque, catálogo y campaña.",
             "<strong>Cafeterías y panaderías</strong>: producto del día y ambiente."]),
   ("img", "mg-1381", "Desayuno frente al lago de Atitlán: comida y lugar en una foto."),
   ("p", "Las sesiones de comida en locación se cotizan a medida. Si tu producto viene empacado y puede venir al estudio, aplican las sesiones de producto, con cotización según tu proyecto."),
  ]),
 ],
 faq=[
  ("¿Qué es la fotografía gastronómica?", "Es la fotografía de comida y bebida hecha con un fin comercial o editorial: menús, redes, empaques, campañas y publicaciones."),
  ("¿Qué tipos de fotografía de comida existen?", "Los más usados son de menú, cenital, detalle o macro, de acción, de ambiente y del origen de los ingredientes."),
  ("¿Qué ángulo es mejor para fotografiar comida?", "Depende del plato: cenital para pizzas y mesas, de frente o a 45 grados para hamburguesas, postres altos y bebidas."),
  ("¿Cuánto cuesta una sesión de fotografía gastronómica?", "En restaurante u hotel se cotiza a medida según el número de platos, ambiente y video. Productos empacados en estudio, con cotización según tu proyecto."),
 ],
 related=["/fotografia-para-restaurantes/", "/articulos/fotos-para-menu-de-restaurante/", "/articulos/como-fotografiar-comida-en-un-restaurante/"],
 cats=[FOOD, VID],
 end=("Comida que se ve como sabe.", "Cuéntame qué cocinas. Te propongo las tomas y una cotización."),
),

# 52 --------------------------------------------------------------------------
dict(path="/articulos/como-fotografiar-comida-en-un-restaurante/", kind="article", date=D,
 rooms=["food"],
 kicker="Artículo · Técnica", about=["Fotografía de comida", "Restaurantes", "Técnica fotográfica"],
 h1="Cómo fotografiar comida en un restaurante",
 title="Cómo fotografiar comida en un restaurante | Sebas Bregni",
 desc="Consejos prácticos para fotografiar los platos de tu restaurante: luz de ventana, ángulo, emplatado, fondo, rapidez y cuándo conviene llamar a un fotógrafo.",
 lead="Si vas a tomar tú mismo las fotos de tus platos, estos consejos te van a ahorrar muchas fotos malas. Y si prefieres delegarlo, te sirven para saber qué pedirle a un fotógrafo.",
 hero="mg-5954", card="g0a8002", hero_btn="Cotizar fotos para mi restaurante",
 aside="Fotos de comida en tu restaurante, cotizadas a medida.",
 sections=[
  dict(id="luz", h="Busca la ventana, apaga el techo", toc="La luz", blocks=[
   ("p", "La luz que más ayuda en un restaurante es la de una ventana grande sin sol directo. Pon la mesa al lado y el plato con la luz entrando de lado o desde atrás: así aparecen las texturas y los brillos. Apaga las luces del techo, que suelen ser amarillas o verdosas y mezclan colores."),
   ("p", "Si el sol entra directo, cuelga una tela blanca o papel de mantequilla en la ventana. Si de un lado queda muy oscuro, una cartulina blanca rebota luz y abre las sombras."),
   ("quote", "La mejor luz del restaurante casi nunca está en el comedor. Está junto a la ventana más grande."),
  ]),
  dict(id="angulo", h="Elige el ángulo según el plato", toc="El ángulo", blocks=[
   ("list", ["<strong>Desde arriba (cenital)</strong>: pizzas, ensaladas, mesas compartidas, platos planos.",
             "<strong>A 45 grados</strong>: la mayoría de platos fuertes, como lo ve el comensal.",
             "<strong>De frente</strong>: hamburguesas, postres altos, vasos y bebidas en capas."]),
   ("pair", "g0a8002", "mg-6033", "Cenital para la pizza, ángulo bajo para los tacos y la bebida."),
  ]),
  dict(id="emplatado", h="Emplata para la cámara", toc="El emplatado", blocks=[
   ("p", "Un plato que se ve perfecto en la mesa puede verse vacío en la foto. La cámara agranda los espacios. Emplata un poco más junto y más alto, limpia los bordes del plato y añade lo frágil al final: las hojas verdes, la salsa, el queso rallado."),
   ("img", "mg-1055", "Crème brûlée con frutos rojos: los bordes limpios y lo frágil al final."),
   ("cta", "¿Prefieres que lo haga yo?", "Llevo la luz a tu restaurante y fotografío con tu cocina. Te mando una cotización para tu menú.", "Cotizar mi menú"),
  ]),
  dict(id="fondo", h="Fondo y utilería", toc="Fondo y utilería", blocks=[
   ("p", "Usa la vajilla y las superficies del restaurante: son parte de tu identidad. Una mesa de madera, un mármol o un mantel de lino funcionan mejor que un fondo neutro. Quita lo que distrae: saleros, servilletas arrugadas, celulares, cubiertos de más."),
   ("pair", "mg-6033", "mg-5954", "Tabla de madera y barra: el fondo es el propio restaurante."),
  ]),
  dict(id="rapidez", h="Sé rápido", toc="La rapidez", blocks=[
   ("p", "Ten todo listo antes de que salga el plato: mesa, luz, ángulo, una foto de prueba con un plato vacío. La comida cambia en minutos: el queso se endurece, el hielo se derrite, las hojas se caen. Las primeras fotos casi siempre son las mejores."),
   ("quote", "Si estás moviendo la luz cuando llega el plato, ya llegaste tarde."),
  ]),
  dict(id="cuando-contratar", h="Cuándo conviene un fotógrafo", toc="Cuándo contratar", blocks=[
   ("list", ["Cuando necesitas el <strong>menú completo</strong> y que todos los platos se vean iguales.",
             "Cuando la foto va a una <strong>carta impresa, valla o anuncio</strong>.",
             "Cuando abres, renuevas o cambias de imagen.",
             "Cuando quieres <strong>ambiente, equipo y video</strong> en la misma sesión."]),
   ("p", "Lo que hago para restaurantes está en " + REST + ", y cómo se organiza y cotiza una sesión de menú, en " + a("/articulos/fotos-para-menu-de-restaurante/", "fotos para el menú de tu restaurante") + "."),
  ]),
 ],
 faq=[
  ("¿Cuál es la mejor luz para fotografiar comida?", "La luz de una ventana grande sin sol directo, entrando de lado o desde atrás del plato. Conviene apagar las luces del techo."),
  ("¿Desde qué ángulo se fotografía la comida?", "Cenital para platos planos y mesas, a 45 grados para la mayoría de platos fuertes y de frente para hamburguesas, postres altos y bebidas."),
  ("¿Cómo hacer que la comida se vea apetitosa en fotos?", "Emplata más compacto, limpia los bordes, añade lo frágil al final y fotografía rápido, apenas sale de la cocina."),
  ("¿Puedo fotografiar mi menú con el celular?", "Para redes del día a día, sí. Para el menú completo, carta impresa o anuncios conviene un fotógrafo por la consistencia y el color."),
 ],
 related=["/articulos/fotos-para-menu-de-restaurante/", "/articulos/que-es-la-fotografia-gastronomica/", "/fotografia-para-restaurantes/"],
 cats=[FOOD],
 end=("Tu menú, con luz de verdad.", "Si prefieres no hacerlo tú, escríbeme. Llevo la luz a tu restaurante."),
),

# 53 --------------------------------------------------------------------------
dict(path="/articulos/fotografia-de-cafe-para-exportar/", kind="article", date=D,
 rooms=["food", "objects"],
 kicker="Artículo · Café", about=["Fotografía de café", "Exportación", "Guatemala"],
 h1="Fotografía de café guatemalteco para exportar",
 title="Fotografía de café guatemalteco para exportar | Sebas Bregni",
 desc="Qué fotos necesita una finca, un tostador o una marca de café de Guatemala para vender afuera: origen, proceso, grano, empaque, taza y personas.",
 lead="Quien compra café de Guatemala desde otro país está comprando un origen que no puede visitar. Las fotos tienen que llevarlo hasta la finca. Esta es la lista para hacerlo bien.",
 hero="mg-1788", card="mg-6168", hero_btn="Cotizar fotos para mi café",
 aside="Empaque en estudio, con cotización según tu proyecto. Finca y proceso, a medida.",
 sections=[
  dict(id="por-que", h="El origen es lo que se vende", toc="Por qué importa", blocks=[
   ("p", "El café guatemalteco ya tiene fama afuera, y nombres como Antigua, Atitlán o Huehuetenango abren puertas. Pero un comprador, una cafetería o un cliente final en otro país recibe decenas de muestras y fichas. Las fotos son lo que hace que tu finca o tu marca se recuerde entre todas."),
   ("quote", "Afuera no venden solo un grano. Venden un lugar, una altura y unas manos."),
  ]),
  dict(id="lista", h="Las fotos que necesitas", toc="La lista", blocks=[
   ("steps", [("El lugar", "La finca, el paisaje, los volcanes o el lago si están cerca. El contexto que nadie más tiene."),
              ("Las personas", "Quienes cosechan, seleccionan y tuestan. Con su autorización y con respeto."),
              ("El proceso", "Cosecha, despulpado, secado, tueste. Cada etapa cuenta calidad."),
              ("El grano", "En macro: cereza, pergamino, grano verde y tostado."),
              ("El empaque", "Packshot limpio para la tienda, el catálogo y las ferias."),
              ("La taza", "El café servido, el método, el ambiente de una cafetería.")]),
   ("pair", "mg-1736", "mg-1788", "Manos en la cosecha y la canasta recién recogida: la misma idea cuenta el origen de un café."),
  ]),
  dict(id="empaque", h="El empaque, en estudio", toc="El empaque", blocks=[
   ("p", "El empaque es la foto que más se usa: en la tienda en línea, en el marketplace, en la ficha para compradores y en las presentaciones de ferias. Va en estudio, sobre fondo blanco o de color, con la misma luz para toda la línea. Esa parte se cotiza según el número de fotos y de empaques:"),
   ("prices",),
   ("p", "Una bolsa de café brillante o metalizada se comporta como un metal: refleja todo. Por eso pide la misma técnica que un producto de lujo. Lo explico en " + a("/articulos/que-es-la-fotografia-de-producto/", "qué es la fotografía de producto") + "."),
   ("cta", "¿Tienes una línea de café?", "Mándame cuántas presentaciones son y si necesitas también la finca. Te armo la propuesta.", "Cotizar mi café"),
  ]),
  dict(id="finca", h="La finca y el proceso, en locación", toc="Finca y proceso", blocks=[
   ("p", "La cosecha tiene temporada, y la luz de montaña cambia rápido. Una sesión en finca se planifica con tiempo: qué etapas del proceso estarán activas ese día, a qué hora hay mejor luz en los cafetales, quién puede salir en las fotos. Se cotiza a medida, según el lugar y los días."),
   ("img", "mg-1381", "Luz de mañana frente al lago de Atitlán: el paisaje también es origen."),
   ("quote", "Planifica la sesión con la cosecha, no con el calendario de la agencia."),
  ]),
  dict(id="afuera", h="Pensando en el comprador de afuera", toc="Para exportar", blocks=[
   ("list", ["Fotos en <strong>alta resolución</strong> para impresos de ferias y catálogos.",
             "Versiones <strong>verticales</strong> para redes y horizontales para web.",
             "Un set de fotos de <strong>personas y lugar</strong> que el comprador pueda usar al contar tu historia.",
             "Los <strong>derechos de uso</strong> claros si el importador va a usar las fotos en su tienda. Más en " + a("/articulos/derechos-de-uso-de-fotos-comerciales/", "derechos de uso de fotos comerciales") + "."]),
   ("p", "Si también necesitas video del proceso para redes o para presentar la finca, se planifica junto a las fotos. Más en " + a("/fotografia-de-cafe/", "fotografía de café") + " y " + VIDEO + "."),
  ]),
 ],
 faq=[
  ("¿Qué fotos necesita una marca de café para exportar?", "El lugar, las personas, el proceso, el grano en macro, el empaque en estudio y la taza servida."),
  ("¿Cuánto cuesta fotografiar el empaque de café?", "En estudio aplican los paquetes de producto, que se cotizan según el proyecto."),
  ("¿Se puede fotografiar en la finca?", "Sí. Las sesiones en finca se cotizan a medida y se planifican según la temporada de cosecha y la luz."),
  ("¿Puede el importador usar mis fotos?", "Depende de lo que acuerdes con el fotógrafo. Conviene dejar el uso por escrito desde la cotización."),
 ],
 related=["/fotografia-de-cafe/", "/articulos/que-es-la-fotografia-gastronomica/", "/articulos/derechos-de-uso-de-fotos-comerciales/"],
 cats=[FOOD, PROD, VID],
 end=("Que el origen se vea desde afuera.", "Cuéntame de tu café y adónde lo vendes. Te propongo las fotos que necesitas."),
),

# 54 --------------------------------------------------------------------------
dict(path="/articulos/como-fotografiar-ropa-para-vender/", kind="article", date=D,
 rooms=["people"],
 kicker="Artículo · Moda", about=["Fotografía de ropa", "E-commerce de moda"],
 h1="Cómo fotografiar ropa para vender",
 title="Cómo fotografiar ropa para vender en línea | Sebas Bregni",
 desc="Cómo fotografiar ropa para tu tienda: con modelo, en maniquí o en plano, qué tomas hacen falta, cómo cuidar el color y los errores que generan devoluciones.",
 lead="La ropa es lo más devuelto en una tienda en línea, y casi siempre por algo que la foto no mostró: el color, el largo, la caída. Así se fotografía para que eso no pase.",
 hero="mg-1022", card="mg-6547", hero_btn="Cotizar fotos de ropa",
 aside="Moda con modelo en estudio, cotizada por looks.",
 sections=[
  dict(id="tres-formas", h="Tres maneras de fotografiar una prenda", toc="Las tres maneras", blocks=[
   ("steps", [("Con modelo", "Muestra la caída, el largo real y el movimiento. Es la que más vende y la que más dudas resuelve."),
              ("En maniquí", "Mantiene la forma de la prenda sin modelo. Útil para catálogos grandes."),
              ("En plano (flat lay)", "La prenda extendida y fotografiada desde arriba. Rápida y buena para redes y básicos.")]),
   ("p", "La mayoría de marcas combinan: modelo para la foto principal y la campaña, plano o maniquí para los detalles y el resto del catálogo."),
  ]),
  dict(id="tomas", h="Las tomas de cada prenda", toc="Las tomas", blocks=[
   ("list", ["<strong>De frente</strong>, cuerpo entero o de la cintura según la prenda.",
             "<strong>De espalda</strong>: la pregunta que nadie hace hasta que la prenda llega.",
             "<strong>De perfil o en movimiento</strong>: cómo cae y cómo se mueve.",
             "<strong>Detalle</strong>: la tela, el botón, la costura, la etiqueta.",
             "<strong>Combinada</strong>: con qué se lleva. Eso vende otra prenda."]),
   ("pair", "mg-9340", "mg-1022", "Una prenda mirando sobre el hombro y una chaqueta en movimiento."),
   ("quote", "La ropa se compra por cómo se mueve, no por cómo cuelga."),
  ]),
  dict(id="color", h="El color, lo más delicado", toc="El color", blocks=[
   ("p", "\"Llegó de otro color\" es el reclamo número uno de cualquier tienda de ropa. La luz del celular, el sol de la tarde o un foco amarillo cambian el tono de una tela. En estudio la luz es constante y neutra, y cada foto se entrega con retoque de color para que la pantalla muestre lo que llega a la casa."),
   ("pair", "g0a7646", "g0a7542", "Un vestido metálico sobre rosado y un kimono sobre rojo: el color de la tela, respetado."),
   ("cta", "¿Tienes una colección por fotografiar?", "Dime cuántas prendas o looks son y dónde vendes. Te propongo cómo fotografiarlas.", "Cotizar mi colección"),
  ]),
  dict(id="preparar", h="Cómo preparar las prendas", toc="Preparación", blocks=[
   ("list", ["Plancha o vaporiza todo antes. Las arrugas se ven el doble en foto.",
             "Quita etiquetas de precio, hilos sueltos y pelusas.",
             "Trae las tallas que le quedan bien a la modelo.",
             "Ordena los looks y anota qué prendas van juntas.",
             "Trae accesorios para combinar: zapatos, carteras, sombreros."]),
   ("img", "mg-6547", "Sombrero de paja y chaleco floral: el look completo, armado antes de la sesión."),
  ]),
  dict(id="accesorios", h="Carteras y accesorios", toc="Accesorios", blocks=[
   ("p", "Los accesorios se fotografían dos veces: solos, como producto, y puestos, para ver la escala. Solos entran en los paquetes de estudio, que se cotizan según el proyecto. En modelo, la sesión se cotiza a medida según los looks."),
   ("pair", "g0a4791", "g0a4974", "Cartera tejida y bolso en la mano: el accesorio en su escala real."),
   ("p", "Todo lo que hago para moda está en " + ROPA + ". Y si vendes en línea, te sirve " + a("/articulos/fotos-para-tienda-en-linea/", "fotos para tienda en línea que venden") + "."),
  ]),
 ],
 faq=[
  ("¿Cómo se fotografía ropa para vender en línea?", "Con modelo, en maniquí o en plano, siempre con luz constante y neutra, y con tomas de frente, espalda, perfil o movimiento y detalle."),
  ("¿Es mejor con modelo o en plano?", "Con modelo se ve la caída y el largo, y resuelve más dudas. En plano es más rápido y sirve para básicos y redes. Muchas marcas combinan las dos."),
  ("¿Por qué la ropa sale de otro color en las fotos?", "Por la luz: el sol, los focos y el celular cambian el tono. En estudio se controla y cada foto lleva retoque de color."),
  ("¿Cuánto cuesta fotografiar una colección de ropa?", "Con modelo se cotiza a medida por looks. Accesorios solos en estudio, con cotización según tu proyecto."),
 ],
 related=["/fotografia-para-marcas-de-ropa/", "/fotografia-de-bolsos-y-accesorios/", "/articulos/fotos-para-tienda-en-linea/"],
 cats=[MODA, PROD],
 end=("Ropa que se ve como llega.", "Cuéntame cuántos looks son y para cuándo lanzas. Te mando la cotización."),
),

# 55 --------------------------------------------------------------------------
dict(path="/articulos/producto-con-mascota-por-que-vende/", kind="article", date=D,
 rooms=["animals", "objects"],
 kicker="Artículo · Marcas pet", about=["Fotografía de producto con mascotas", "Marcas para mascotas"],
 h1="Producto con mascota: por qué ayuda a vender",
 title="Fotos de producto con mascota: por qué ayudan a vender",
 desc="Por qué las fotos de producto con perros y gatos funcionan para marcas pet: escala, confianza y emoción. Qué productos se fotografían así y cómo es la sesión.",
 lead="Quien compra para su mascota no está comprando un objeto. Está pensando en su perro o en su gato. Una foto con un animal de verdad le ahorra imaginarlo.",
 hero="g0a8317", card="mg-9113", hero_btn="Cotizar sesión con mascota",
 aside="Producto con mascota incluido en todos los paquetes.",
 sections=[
  dict(id="emocion", h="La compra es emocional", toc="La emoción", blocks=[
   ("p", "Una cama, un collar o un juguete se eligen pensando en alguien de la familia. La foto del producto solo responde qué es; la foto con una mascota responde cómo se va a ver en el mío, y si le va a gustar. Esa es la pregunta que decide la compra."),
   ("quote", "La mascota no es el adorno de la foto. Es la prueba de que el producto funciona."),
  ]),
  dict(id="tres-razones", h="Tres cosas que la mascota aporta", toc="Lo que aporta", blocks=[
   ("steps", [("Escala", "Con un perro al lado, se entiende si la cama es para un chihuahua o para un pastor."),
              ("Prueba de uso", "Un arnés puesto muestra cómo ajusta. Un juguete en acción muestra que divierte."),
              ("Atención", "En un feed lleno de productos, una mirada de perro o un gato saltando detienen el dedo.")]),
   ("pair", "g0a8317", "mg-9113", "Un arnés puesto y un juguete en acción: escala y prueba de uso."),
  ]),
  dict(id="productos", h="Qué productos se fotografían así", toc="Productos", blocks=[
   ("list", ["Collares, arneses y correas.", "Camas, cojines y mantas.", "Juguetes, rascadores y accesorios.",
             "Ropa para mascotas.", "Alimento, snacks y comederos."]),
   ("p", "La regla que uso: primero la foto del producto solo, limpia, para la tienda. Después, con la mascota, para la campaña y las redes. Así no dependes de que el animal coopere para tener la foto de catálogo."),
   ("cta", "¿Tienes una marca para mascotas?", "Cuéntame qué productos tienes y si tu marca ya tiene su mascota. Armamos la sesión.", "Cotizar con mascota"),
  ]),
  dict(id="la-sesion", h="Cómo es una sesión con animales", toc="La sesión", blocks=[
   ("p", "Con paciencia. La mascota llega, conoce el estudio y se calma antes de empezar. La luz ya está lista para no perder el momento cuando mira a la cámara. Se trabaja con premios, juguetes y pausas. El manejo básico de la mascota va incluido en los paquetes."),
   ("pair", "g0a4282", "mg-9230", "Un collie que sonríe y un gatito que mira hacia arriba."),
   ("quote", "Un animal tranquilo da mejores fotos que uno apurado."),
  ]),
  dict(id="precio", h="Lo que cuesta", blocks=[
   ("prices",),
   ("p", "El precio es el mismo con o sin mascota. Todo el detalle de cómo funciona en " + MASC + ". Y más retratos de perros y gatos en " + a("/fotografia-de-mascotas/", "fotografía de mascotas") + "."),
  ]),
 ],
 faq=[
  ("¿Por qué usar mascotas en fotos de producto?", "Porque muestran la escala, prueban el uso y generan emoción. Quien compra para su mascota se imagina a la suya con el producto."),
  ("¿Cuesta más una sesión de producto con mascota?", "No. Producto con mascota y el manejo básico del animal están incluidos en los paquetes de 5, 10 y 15 fotos."),
  ("¿Qué pasa si la mascota no coopera?", "Se trabaja a su ritmo, con pausas y premios. Por eso primero se fotografía el producto solo."),
  ("¿Fotografías perros y gatos?", "Sí, los dos. Los gatos piden más paciencia y se planifica más tiempo con ellos."),
 ],
 related=["/fotografia-de-producto/con-mascotas/", "/articulos/sesion-de-producto-en-estudio-paso-a-paso/", "/articulos/fondo-blanco-packshot-o-lifestyle/"],
 cats=[PETS, PROD],
 end=("Tu producto, con su mejor modelo.", "Cuéntame qué vendes y quién viene a la sesión."),
),

# 56 --------------------------------------------------------------------------
dict(path="/articulos/como-hacer-un-video-comercial-de-producto/", kind="article", date=D,
 rooms=["moving-image", "objects", "jewelry"],
 kicker="Artículo · Video", about=["Video comercial", "Video de producto"],
 h1="Cómo hacer un video comercial de un producto",
 title="Cómo hacer un video comercial de un producto | Sebas Bregni",
 desc="Cómo se hace un video comercial de producto, de la idea a la entrega: guion de tomas, luz, movimiento, ritmo, sonido y versiones para redes, web y anuncios.",
 lead="Un buen video de producto se parece más a una coreografía que a una grabación. Te cuento cómo se arma, paso a paso, con ejemplos de la sala Films.",
 hero="citizen-1", card="triumph-front", hero_btn="Cotizar un video",
 aside="Video de producto y reels, cotizados a medida.",
 sections=[
  dict(id="idea", h="Una sola idea por video", toc="La idea", blocks=[
   ("p", "El error más común es querer contar todo: el producto, sus diez beneficios, la historia de la marca. Un video de producto funciona mejor con una sola idea. Que el reloj es preciso. Que la lata está helada. Que la moto tiene presencia. Todo lo demás sale de ahí."),
   ("quote", "Si el video tiene que decir diez cosas, no va a decir ninguna."),
  ]),
  dict(id="tomas", h="La lista de tomas", toc="Las tomas", blocks=[
   ("steps", [("Apertura", "La toma que detiene: un detalle, un reflejo, un movimiento inesperado."),
              ("El producto completo", "Que se entienda qué es y cómo es."),
              ("Los detalles", "Texturas, mecanismos, acabados. Donde se nota la calidad."),
              ("En uso", "En la mano, puesto, servido, encendido."),
              ("Cierre", "El producto limpio con espacio para el logo o el texto.")]),
   ("video", "film-citizen", "Video del reloj Citizen: detalle, giro y reflejo, en la sala Films."),
  ]),
  dict(id="luz-y-movimiento", h="Luz y movimiento", toc="Luz y movimiento", blocks=[
   ("p", "En foto, la luz se arma una vez. En video, algo se mueve: la cámara, el producto o la luz misma. Un reflejo que recorre el metal o una sombra que pasa por la carrocería dan la sensación de lujo sin decir una palabra. Por eso, cuando las fotos y el video se hacen juntos, conviene diseñar la luz para las dos cosas."),
   ("pair", "triumph-front", "stark-side", "Dos motos en estudio: la luz se diseña para la foto y para el movimiento de cámara."),
   ("cta", "¿Tienes un producto que merece moverse?", "Cuéntame qué es y dónde se va a publicar el video. Te propongo la lista de tomas.", "Hablar de mi video"),
  ]),
  dict(id="ritmo", h="Ritmo, sonido y duración", toc="Ritmo y sonido", blocks=[
   ("p", "La edición decide si un video se ve completo o se abandona. En redes, los primeros segundos cuentan más que el final. La música marca el ritmo de los cortes, y el sonido del producto (un clic, un motor, una lata que se abre) hace que se sienta real."),
   ("video", "film-triumph", "Video de la Triumph Speed Twin 1200: el motor también se escucha."),
   ("quote", "El sonido de una lata al abrirse vende más que cualquier texto en pantalla."),
  ]),
  dict(id="versiones", h="Versiones para cada lugar", toc="Versiones", blocks=[
   ("list", ["<strong>Vertical 9:16</strong>: reels, historias, TikTok.",
             "<strong>Horizontal 16:9</strong>: web, YouTube, pantallas.",
             "<strong>Cuadrado o 4:5</strong>: feed y algunos anuncios.",
             "<strong>Cortes cortos</strong> de pocos segundos para pauta."]),
   ("p", "Cuantas más versiones, más edición, así que conviene definirlas al cotizar. Lo explico en " + a("/articulos/formatos-de-video-para-redes-sociales/", "formatos de video para redes sociales") + " y cómo se arma el presupuesto en " + a("/articulos/cuanto-cuesta-un-video-publicitario/", "cuánto cuesta un video publicitario") + "."),
   ("p", "El servicio, en " + a("/video-de-producto/", "video de producto") + ". Más films en " + VIDEO + "."),
  ]),
 ],
 faq=[
  ("¿Cómo se hace un video comercial de un producto?", "Se define una sola idea, se arma una lista de tomas (apertura, producto, detalles, uso y cierre), se diseña la luz para el movimiento, se edita con ritmo y sonido, y se exportan las versiones para cada plataforma."),
  ("¿Cuánto debe durar un video de producto?", "Depende de dónde se publica. Para redes y anuncios suelen funcionar los videos cortos; para web o presentaciones, algo más largo."),
  ("¿Se pueden hacer fotos y video el mismo día?", "Sí, y es lo ideal: se aprovecha la misma luz, el mismo producto y la misma producción."),
  ("¿Cuánto cuesta un video de producto?", "Se cotiza a medida según tomas, duración, versiones, locación y música."),
 ],
 related=["/video-de-producto/", "/articulos/cuanto-cuesta-un-video-publicitario/", "/articulos/formatos-de-video-para-redes-sociales/"],
 cats=[VID, JOY, MOTO],
 end=("Tu producto, en movimiento.", "Cuéntame qué quieres mostrar. Te mando la lista de tomas y la cotización."),
),

# 57 --------------------------------------------------------------------------
dict(path="/articulos/fotos-de-producto-con-celular/", kind="article", date=D,
 rooms=["objects"],
 kicker="Artículo · Hazlo tú", about=["Fotografía de producto", "Fotografía con celular"],
 h1="Cómo tomarle fotos a un producto con celular",
 title="Cómo tomarle fotos a un producto con celular | Sebas Bregni",
 desc="Guía práctica para fotografiar tus productos con el celular: luz de ventana, fondo, rebotes, ángulo, estabilidad y edición básica. Y cuándo ya no alcanza.",
 lead="Si estás empezando, el celular te puede dar fotos dignas. No hace falta equipo caro: hace falta entender la luz. Estos son los pasos que le daría a un amigo que empieza su tienda.",
 hero="g0a3428", card="mg-1965", hero_btn="Cotizar en estudio",
 aside="Cuando el celular no alcance: estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="luz", h="1. La luz: una ventana sin sol directo", toc="La luz", blocks=[
   ("p", "Pon una mesa junto a una ventana grande, a una hora en que no entre el sol directo. Esa luz suave es la base de casi todo. Apaga las luces de la habitación para que no se mezclen colores. Si el sol entra, cubre la ventana con una cortina blanca delgada o papel de mantequilla."),
   ("quote", "No necesitas otra cámara. Necesitas otra ventana."),
  ]),
  dict(id="fondo", h="2. El fondo: una curva sin esquinas", toc="El fondo", blocks=[
   ("p", "Una cartulina blanca o de color, apoyada contra la pared y curvada hasta la mesa, hace un fondo sin línea de horizonte. Es lo mismo que se usa en estudio, en pequeño. Que esté limpia y sin arrugas: la cámara las ve todas."),
   ("pair", "g0a3428", "mg-1965", "Fondo blanco y fondo de color: el mismo principio de la cartulina curvada, en estudio."),
  ]),
  dict(id="rebote", h="3. Rebota la luz", toc="El rebote", blocks=[
   ("p", "Del lado contrario a la ventana, el producto queda en sombra. Una cartulina blanca o un pedazo de duroport frente a esa sombra devuelve luz y la suaviza. Si el producto brilla, prueba también con una cartulina negra: oscurece los bordes y le da forma."),
   ("cta", "¿Tus productos brillan y no logras controlarlos?", "Metal, vidrio y empaques metalizados son lo más difícil. En estudio se resuelven. Te cuento cómo.", "Preguntar por mi producto"),
  ]),
  dict(id="camara", h="4. La cámara del celular", toc="La cámara", blocks=[
   ("list", ["<strong>Limpia el lente.</strong> Parece obvio y es la causa de muchas fotos lechosas.",
             "<strong>No uses el zoom digital ni el modo retrato</strong> para producto: inventa bordes.",
             "<strong>Aléjate un poco y usa el lente 2x o 3x</strong> si tu celular lo tiene. Deforma menos.",
             "<strong>Apoya el celular</strong> en algo fijo o en un trípode pequeño. Todas las fotos quedarán igual.",
             "<strong>Toca el producto en la pantalla</strong> para enfocar y baja un poco la exposición si se quema el blanco.",
             "<strong>Apaga el flash.</strong> Siempre."]),
  ]),
  dict(id="edicion", h="5. Edición básica", toc="La edición", blocks=[
   ("p", "Con la app de fotos del celular basta: endereza, recorta, ajusta un poco la luz y revisa que el color se parezca al producto real. Compáralo en la mano. No uses filtros: lo que el cliente ve tiene que ser lo que recibe."),
   ("quote", "Si el color no es real, la foto no te vende. Te genera devoluciones."),
  ]),
  dict(id="cuando-no-alcanza", h="Cuándo el celular ya no alcanza", toc="Cuándo no alcanza", blocks=[
   ("list", ["Cuando tu producto es de <strong>metal, vidrio o brilla</strong>.",
             "Cuando necesitas que <strong>todo el catálogo</strong> se vea igual.",
             "Cuando las fotos van a <strong>anuncios pagados, empaque o impresos</strong>.",
             "Cuando el tiempo que gastas en fotos se lo estás quitando a vender."]),
   ("img", "citizen-1", "Un reloj de perfil: el metal se dibuja con luz de estudio."),
   ("p", "En ese momento, una sesión de estudio cuesta menos de lo que se piensa: " + PPROD + ". Por qué la diferencia se nota, en " + a("/articulos/que-es-la-fotografia-de-producto/", "qué es la fotografía de producto") + "."),
  ]),
 ],
 faq=[
  ("¿Cómo tomar fotos de producto con el celular?", "Junto a una ventana sin sol directo, con una cartulina curvada de fondo, otra blanca para rebotar luz, el celular fijo, sin flash y sin filtros."),
  ("¿Qué fondo uso para fotos de producto en casa?", "Una cartulina blanca o de color curvada entre la pared y la mesa, para que no se vea la esquina."),
  ("¿Qué app uso para editar fotos de producto?", "La app de fotos del propio celular alcanza para enderezar, recortar y ajustar luz y color. Evita los filtros."),
  ("¿Cuándo conviene contratar un fotógrafo de producto?", "Cuando el producto brilla, cuando necesitas un catálogo consistente o cuando las fotos van a anuncios, empaques o impresos."),
 ],
 related=["/articulos/que-es-la-fotografia-de-producto/", "/articulos/caja-de-luz-para-fotografia-de-producto/", "/articulos/fondos-para-fotografia-de-producto/"],
 cats=[PROD],
 end=("Cuando quieras dar el siguiente paso.", "Mándame una foto con tu celular de lo que vendes. Te digo cómo lo haría en estudio."),
),

# 58 --------------------------------------------------------------------------
dict(path="/articulos/lugares-para-sesion-de-fotos-en-guatemala/", kind="article", date=D,
 rooms=["people", "weddings", "nature"],
 kicker="Artículo · Locaciones", about=["Sesión de fotos", "Guatemala", "Antigua Guatemala", "Lago de Atitlán"],
 h1="Lugares para sesión de fotos en Guatemala y Antigua",
 title="Lugares para una sesión de fotos en Guatemala y Antigua",
 desc="Dónde hacer una sesión de fotos en Guatemala: Antigua, el lago de Atitlán, la ciudad y la selva. Qué ofrece cada lugar, a qué hora ir y qué preguntar antes.",
 lead="Guatemala tiene volcanes, lago, ciudades coloniales y selva a pocas horas de distancia. Estos son los lugares que más funcionan para una sesión y lo que conviene saber antes de ir.",
 hero="mg-1381", card="0g0a5171", hero_btn="Planear una sesión",
 aside="Sesiones en estudio o en locación en Guatemala.",
 sections=[
  dict(id="antigua", h="Antigua Guatemala", toc="Antigua", blocks=[
   ("p", "Calles empedradas, fachadas de colores, arcos, ruinas de iglesias y el volcán de Agua al fondo. Antigua es la locación más pedida para moda, retrato, preboda y bodas. El Arco de Santa Catalina y el Cerro de la Cruz son los puntos más conocidos; las calles laterales, con menos gente, suelen dar mejores fotos."),
   ("pair", "0g0a5123", "0g0a5171", "Arcos, ventanas y fachadas: la arquitectura como fondo."),
   ("p", "Muchas ruinas, hoteles y casas coloniales cobran entrada o piden permiso para sesiones con equipo. Pregunta antes de llegar, sobre todo si es una sesión comercial."),
   ("quote", "En Antigua, la mejor foto casi nunca está frente al arco. Está dos cuadras más allá."),
  ]),
  dict(id="atitlan", h="El lago de Atitlán", toc="Atitlán", blocks=[
   ("p", "Tres volcanes sobre el lago y pueblos a la orilla, cada uno con su carácter. Funciona para hoteles, restaurantes, moda y producto con paisaje. La mejor luz es temprano en la mañana, cuando el lago suele estar quieto; por la tarde el viento y la bruma cambian todo."),
   ("img", "mg-1381", "Desayuno en una terraza frente al lago de Atitlán y el volcán."),
   ("cta", "¿Quieres fotos para tu marca en locación?", "Cuéntame qué producto o lugar quieres mostrar y dónde. Te propongo horario y cotización.", "Planear mi sesión"),
  ]),
  dict(id="ciudad", h="Ciudad de Guatemala", toc="La ciudad", blocks=[
   ("p", "Para un look urbano y contemporáneo: el Centro Histórico, con el Palacio Nacional y la Plaza de la Constitución; zonas con murales y arquitectura moderna; centros comerciales al aire libre con fachadas cuidadas. Es la opción práctica cuando la marca y el equipo están en la ciudad."),
   ("pair", "mg-8464", "mg-8574", "Moda con identidad guatemalteca: la ciudad y lo local como parte del estilo."),
  ]),
  dict(id="selva", h="Selva, ruinas y naturaleza", toc="Selva y ruinas", blocks=[
   ("p", "El norte del país tiene selva y sitios mayas que no se parecen a nada más. Son locaciones de viaje, no de una tarde: piden planificación, permisos y tiempo. Para campañas con mucha personalidad o para video de marca, pocas cosas se ven tan distintas."),
   ("video", "film-jungle", "Video de selva, lago y ruinas mayas, de la sala Films."),
  ]),
  dict(id="estudio", h="O en estudio", toc="El estudio", blocks=[
   ("p", "La locación da contexto; el estudio da control. Para producto, joyería y gran parte de la moda, el estudio es más rápido, no depende del clima y permite que toda una serie se vea igual. En el mío hay cinco fondos: blanco, rojo, rosado, verde y celeste."),
   ("pair", "g0a7646", "mg-1022", "Moda en estudio: fondo de color y movimiento, sin depender del clima."),
   ("list", ["<strong>Antes de elegir locación</strong>, pregunta por permisos y costos de entrada.",
             "Ve a la <strong>misma hora</strong> de la sesión unos días antes para ver la luz.",
             "Ten un <strong>plan B</strong> techado en época de lluvia.",
             "Calcula el <strong>traslado</strong>: Antigua y Atitlán son medio día de viaje con equipo."]),
  ]),
 ],
 faq=[
  ("¿Dónde hacer una sesión de fotos en Antigua Guatemala?", "El Arco de Santa Catalina, el Cerro de la Cruz, las calles empedradas laterales, ruinas y casas coloniales. Muchas ruinas y hoteles piden permiso o cobran entrada."),
  ("¿Cuál es la mejor hora para fotos en el lago de Atitlán?", "Temprano en la mañana, cuando la luz es suave y el lago suele estar quieto."),
  ("¿Se necesita permiso para hacer fotos en Antigua?", "En espacios privados, ruinas y algunos sitios sí. Conviene preguntar antes, sobre todo para sesiones comerciales."),
  ("¿Es mejor estudio o locación?", "Locación para contexto e historia; estudio para control, rapidez y series consistentes. Muchas campañas combinan las dos."),
 ],
 related=["/articulos/fotografia-hotelera/", "/fotografia-para-marcas-de-ropa/", "/fotografia-publicitaria/"],
 cats=[MODA, BODAS, FOOD, NAT],
 end=("Elegimos el lugar juntos.", "Cuéntame qué quieres fotografiar. Te propongo dónde, a qué hora y cuánto cuesta."),
),

# 59 --------------------------------------------------------------------------
dict(path="/articulos/fotos-de-producto-para-navidad/", kind="article", date=D,
 rooms=["objects", "jewelry"],
 kicker="Artículo · Temporadas", about=["Fotografía de producto", "Navidad", "Calendario de campañas"],
 h1="Fotos de producto para Navidad: cuándo reservar",
 title="Fotos de producto para Navidad: cuándo reservar la sesión",
 desc="Cuándo hacer las fotos de producto para Navidad, qué tomas preparar, cómo darles ambiente navideño sin que envejezcan y cómo planificar la temporada.",
 lead="Diciembre se vende en octubre. Las marcas que llegan con fotos listas a noviembre tienen todo el mes para publicar; las que reservan en diciembre, llegan tarde. Así se planifica.",
 hero="0g0a3431", card="g0a0187", hero_btn="Reservar mi sesión",
 aside="Sesión de producto con cotización según tu proyecto. Reserva con 50%.",
 sections=[
  dict(id="calendario", h="El calendario al revés", toc="El calendario", blocks=[
   ("p", "Una campaña de Navidad no empieza el 1 de diciembre. Empieza cuando la gente empieza a buscar regalos, y eso pasa antes. Si cuentas hacia atrás desde la fecha en que quieres publicar, la sesión cae casi siempre en octubre o a inicios de noviembre."),
   ("steps", [("Septiembre", "Decidir qué productos van a ser la campaña y pedir cotización."),
              ("Octubre", "Sesión de fotos. Tiempo para elegir, retocar y hacer cambios."),
              ("Noviembre", "Fotos en la tienda, anuncios listos, contenido programado."),
              ("Diciembre", "Publicar y vender. No fotografiar.")]),
   ("quote", "Diciembre se vende en octubre."),
  ]),
  dict(id="si-ya-es-tarde", h="Si ya es tarde", toc="Si ya es tarde", blocks=[
   ("p", "Si estás leyendo esto con la temporada encima, todavía se puede: prioriza los productos estrella, reserva lo antes posible y pide primero las fotos que vas a usar en anuncios. Las dos rondas de cambios incluidas ayudan a ajustar rápido."),
   ("cta", "¿Necesitas fotos para esta temporada?", "Escríbeme hoy los productos y la fecha en que quieres publicar. Te digo qué alcanzamos.", "Reservar ya"),
  ]),
  dict(id="ambiente", h="Ambiente navideño que no envejece", toc="El ambiente", blocks=[
   ("p", "La trampa de las fotos navideñas es que solo sirven un mes. Una manera de evitarlo es hacer dos versiones de cada producto: una limpia, para la tienda todo el año, y otra con ambiente de regalo para la campaña. Los rojos, los dorados, una caja, un moño o unas flores bastan para decir \"regalo\" sin llenar la foto de adornos."),
   ("pair", "0g0a3431", "coke-red", "Un anillo en su estuche y un producto sobre rojo: regalo sin exceso de adornos."),
   ("p", "En el estudio hay fondo rojo, que es el aliado obvio de la temporada, además de blanco, rosado, verde y celeste."),
  ]),
  dict(id="que-fotos", h="Qué fotos preparar", toc="Qué fotos", blocks=[
   ("list", ["<strong>El producto como regalo</strong>: en su empaque, con caja o moño.",
             "<strong>Sets y combos</strong>: varios productos juntos, si vas a venderlos así.",
             "<strong>Versiones para anuncios</strong>, con espacio para texto.",
             "<strong>Formato vertical</strong> para historias y reels.",
             "<strong>La versión limpia</strong> del mismo producto, para después de diciembre."]),
   ("img", "g0a0187", "Joyería sobre flores: una foto que funciona en temporada y fuera de ella."),
  ]),
  dict(id="precio", h="Lo que cuesta", blocks=[
   ("prices",),
   ("p", "La fecha se aparta con el 50% de anticipo, así que en temporada alta conviene no dejarlo para última hora. Todo el detalle en " + PPROD + ". Y para las otras fechas del año: " + a("/articulos/black-friday-fotos-para-e-commerce/", "Black Friday") + ", " + a("/articulos/san-valentin-joyeria-y-restaurantes/", "San Valentín") + " y " + a("/articulos/campana-dia-de-la-madre/", "Día de la Madre") + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuándo hacer las fotos de producto para Navidad?", "Lo ideal es en octubre o a inicios de noviembre, para tener noviembre completo para subir fotos, preparar anuncios y programar contenido."),
  ("¿Cómo dar ambiente navideño a fotos de producto?", "Con poco: fondo rojo, dorados, una caja de regalo o un moño. Y conviene hacer también una versión limpia que sirva todo el año."),
  ("¿Cuánto cuesta una sesión de producto para Navidad?", "Como cualquier sesión, se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son."),
  ("¿Cómo reservo una fecha en temporada alta?", "Con el 50% de anticipo. En temporada conviene reservar con anticipación."),
 ],
 related=["/articulos/black-friday-fotos-para-e-commerce/", "/articulos/campana-dia-de-la-madre/", "/fotografia-de-producto/precios/"],
 cats=[PROD, JOY],
 end=("Que diciembre te encuentre listo.", "Dime qué productos quieres vender y cuándo quieres publicar. Te propongo fecha de sesión."),
),

# 60 --------------------------------------------------------------------------
dict(path="/articulos/campana-dia-de-la-madre/", kind="article", date=D,
 rooms=["jewelry", "objects", "people"],
 kicker="Artículo · Temporadas", about=["Día de la Madre", "Fotografía de joyería", "Calendario de campañas"],
 h1="Campaña Día de la Madre para joyerías y tiendas",
 title="Campaña Día de la Madre: fotos para joyerías y tiendas",
 desc="Cómo preparar las fotos de una campaña del Día de la Madre en Guatemala (10 de mayo) para joyerías y tiendas: cuándo hacerlas, qué tomas y qué tono.",
 lead="En Guatemala, el 10 de mayo es una de las fechas de mayor venta del año para joyerías, flores, restaurantes y tiendas. Una campaña que se ve bien empieza a armarse mucho antes.",
 hero="g0a3513b", card="0g0a3431", hero_btn="Planear mi campaña",
 aside="Joyería en estudio o con modelo, con cotización según tu proyecto.",
 sections=[
  dict(id="cuando", h="Cuándo empezar", toc="Cuándo empezar", blocks=[
   ("p", "La gente empieza a buscar el regalo semanas antes del 10 de mayo. Para tener las fotos en la tienda y los anuncios listos desde finales de abril, la sesión tiene que estar hecha antes."),
   ("steps", [("Marzo", "Elegir piezas o productos de la campaña y la idea. Pedir cotización."),
              ("Inicios de abril", "Sesión de fotos y, si hay, video."),
              ("Mediados de abril", "Selección, retoque y rondas de cambios."),
              ("Finales de abril", "Fotos publicadas, anuncios corriendo.")]),
   ("quote", "El 10 de mayo se vende desde abril."),
  ]),
  dict(id="tono", h="El tono: cariño, no cliché", toc="El tono", blocks=[
   ("p", "Las campañas del Día de la Madre tienden a parecerse: rosado, corazones, letras cursivas. Lo que más funciona suele ser lo contrario: fotos elegantes y cálidas, con luz suave, flores reales y la pieza como protagonista. Que el producto se vea como algo que de verdad se quiere regalar."),
   ("pair", "0g0a3431", "g0a0177", "Un anillo junto a rosas blancas y un dije sobre ave del paraíso: flores reales, sin exceso."),
  ]),
  dict(id="joyeria", h="Para joyerías", toc="Joyerías", blocks=[
   ("list", ["<strong>La pieza sola</strong>, limpia, para la tienda.",
             "<strong>En su estuche</strong>, lista para regalar.",
             "<strong>En bodegón</strong>, con flores o telas.",
             "<strong>Puesta en modelo</strong>, para la escala y la emoción.",
             "<strong>Sets</strong>: aretes, collar y pulsera juntos."]),
   ("pair", "g0a3513b", "g0a0187", "Un arete en modelo y un set sobre flores."),
   ("p", "Cómo se resuelven los reflejos y el detalle está en " + a("/articulos/como-se-fotografia-la-joyeria/", "cómo se fotografía la joyería") + "."),
   ("cta", "¿Tu joyería ya tiene la campaña de mayo?", "Mándame qué piezas quieres destacar. Te propongo la sesión y te digo hasta qué fecha alcanzamos.", "Planear mi campaña"),
  ]),
  dict(id="tiendas", h="Para tiendas y restaurantes", toc="Tiendas y restaurantes", blocks=[
   ("p", "Carteras, perfumes, cosmética, ropa o un menú especial siguen la misma lógica: una versión limpia del producto y otra con el contexto del regalo. Un restaurante con menú de temporada necesita sus platos fotografiados antes de que empiece la promoción, no el mismo día."),
   ("pair", "g0a3507a", "g0a4791", "Un perfume y una cartera: regalos que se fotografían como tal."),
  ]),
  dict(id="precio", h="Lo que cuesta", blocks=[
   ("prices",),
   ("p", "Las piezas en estudio entran en los paquetes. Con modelo, maquillaje o video se cotiza a medida. Más en " + JOYA + " y " + PRECIOS + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuándo es el Día de la Madre en Guatemala?", "El 10 de mayo."),
  ("¿Cuándo hacer las fotos para el Día de la Madre?", "A inicios de abril, para tener las fotos y los anuncios listos desde finales de abril."),
  ("¿Qué fotos necesita una joyería para el Día de la Madre?", "La pieza sola, en su estuche, en bodegón, puesta en modelo y los sets."),
  ("¿Cuánto cuesta una sesión de joyería?", "En estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son. Con modelo se cotiza a medida."),
 ],
 related=["/articulos/como-se-fotografia-la-joyeria/", "/articulos/san-valentin-joyeria-y-restaurantes/", "/fotografia-de-joyeria-y-relojes/"],
 cats=[JOY, PROD, MODA],
 end=("Mayo empieza en marzo.", "Cuéntame qué quieres vender el 10 de mayo y armamos la sesión a tiempo."),
),

# 61 --------------------------------------------------------------------------
dict(path="/articulos/por-que-cuesta-fotografiar-relojes/", kind="article", date=D,
 rooms=["jewelry"],
 kicker="Artículo · Relojes", about=["Fotografía de relojes", "Técnica fotográfica"],
 h1="Fotos de relojes: por qué cuesta que se vean bien",
 title="Fotos de relojes: por qué cuesta que se vean bien",
 desc="Por qué fotografiar un reloj es tan difícil: cristal, metal pulido, esfera, la hora 10:10, polvo y escala. Cómo se resuelve en estudio, con fotos reales.",
 lead="Un reloj reúne en pocos centímetros todo lo difícil de la fotografía de producto: un cristal que refleja, un metal que espejea, una esfera llena de detalle y polvo que se ve enorme.",
 hero="citizen-1", card="g0a3474", hero_btn="Cotizar fotos de relojes",
 aside="Relojes en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="cristal", h="El cristal: un espejo sobre la esfera", toc="El cristal", blocks=[
   ("p", "Lo primero que se interpone entre la cámara y la esfera es el cristal. Curvo o plano, refleja las luces, la cámara y todo lo que hay en el estudio. Si no se controla, la esfera queda tapada por una mancha blanca o por el reflejo del propio fotógrafo."),
   ("p", "La solución está en decidir qué se refleja: la cámara se esconde detrás de un panel negro, las luces se mueven hasta que el reflejo cae fuera de la esfera o se convierte en un degradado elegante."),
   ("pair", "citizen-3", "g0a0005", "La esfera a través del cristal: cada reflejo está decidido."),
  ]),
  dict(id="metal", h="El metal: se dibuja con luz", toc="El metal", blocks=[
   ("p", "Una caja de acero pulido no tiene color propio: es lo que refleja. Por eso el metal se ilumina con superficies grandes de luz suave que lo hacen brillar de forma continua, y con tarjetas negras que le dan bordes definidos. Así se lee el volumen de la caja y la forma de los eslabones."),
   ("img", "citizen-1", "Un cronógrafo de perfil sobre negro: el bisel y la corona definidos con luz."),
   ("quote", "Un reloj no tiene color. Tiene los reflejos que tú decides ponerle."),
  ]),
  dict(id="detalle", h="Esfera, polvo y la hora", toc="Los detalles", blocks=[
   ("list", ["<strong>Polvo y huellas.</strong> A esta escala, una mota parece una piedra. El reloj se limpia y se manipula con guantes.",
             "<strong>La hora.</strong> En catálogo es tradición poner las agujas cerca de las 10:10: enmarcan el logo y dejan ver la esfera.",
             "<strong>La nitidez.</strong> En macro, la zona enfocada es delgada. A veces se unen varias tomas para que todo quede nítido.",
             "<strong>El segundero.</strong> Si el reloj está andando, se mueve en cada toma. Hay que tenerlo en cuenta al unir fotos."]),
   ("cta", "¿Vendes relojes?", "Mándame los modelos y para qué necesitas las fotos. Te propongo fondo, luz y paquete.", "Cotizar mis relojes"),
  ]),
  dict(id="escala", h="La escala y el estuche", toc="Escala y estuche", blocks=[
   ("p", "Un reloj solo sobre fondo negro puede parecer de cualquier tamaño. En la muñeca, en la mano o en su estuche se entiende cómo es en la vida real, y la foto del estuche abierto, además, vende la experiencia de regalarlo."),
   ("pair", "g0a3474", "cover-jewelry", "En su estuche y con correa de tela: el contexto da escala."),
  ]),
  dict(id="precio", h="Lo que cuesta", blocks=[
   ("prices",),
   ("p", "Los relojes entran en los mismos paquetes que cualquier producto. Más sobre este trabajo en " + a("/fotografia-de-relojes/", "fotografía de relojes") + " y en " + a("/articulos/como-se-fotografia-la-joyeria/", "cómo se fotografía la joyería") + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Por qué es difícil fotografiar relojes?", "Porque el cristal y el metal pulido reflejan todo lo que los rodea, la esfera tiene detalles muy pequeños y cualquier polvo se ve enorme en macro."),
  ("¿Por qué los relojes en fotos marcan las 10:10?", "Es una tradición del catálogo: las agujas enmarcan el logo y dejan ver la esfera, y la composición se ve equilibrada."),
  ("¿Cómo se evitan los reflejos en el cristal de un reloj?", "Controlando qué se refleja: escondiendo la cámara tras un panel negro y moviendo las luces hasta que el reflejo cae fuera de la esfera."),
  ("¿Cuánto cuesta fotografiar relojes?", "En mi estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son."),
 ],
 related=["/fotografia-de-relojes/", "/articulos/como-se-fotografia-la-joyeria/", "/articulos/cuanto-cuesta-la-fotografia-de-producto/"],
 cats=[JOY, PROD, VID],
 end=("Cada reflejo, en su lugar.", "Cuéntame qué relojes tienes y para qué. Te respondo con fondo, luz y fecha."),
),

# 62 --------------------------------------------------------------------------
dict(path="/articulos/fotos-de-perfume-y-cosmetica/", kind="article", date=D,
 rooms=["people", "objects"],
 kicker="Artículo · Belleza", about=["Fotografía de perfumes", "Fotografía de cosmética", "Fotografía de belleza"],
 h1="Fotos de perfume y cosmética",
 title="Fotos de perfume y cosmética: cómo se hacen | Sebas Bregni",
 desc="Cómo se fotografían perfumes, cremas, labiales y maquillaje: vidrio, líquidos, texturas, producto solo y en modelo. Qué tomas necesita una marca de belleza.",
 lead="Un perfume no se puede oler a través de la pantalla y un labial no se puede probar. La foto tiene que hacer ese trabajo: mostrar el vidrio, el color y la textura, y despertar el deseo.",
 hero="g0a3507a", card="g0a3507", hero_btn="Cotizar fotos de belleza",
 aside="Producto de belleza en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="vidrio", h="El frasco: vidrio y líquido", toc="El frasco", blocks=[
   ("p", "Un frasco de perfume es vidrio, líquido y metal en un solo objeto. El vidrio transparente casi no se ve si no se dibuja con luz: se usan bordes oscuros o claros para marcar su forma. El líquido, en cambio, brilla cuando la luz pasa a través de él, por eso muchas veces se ilumina desde atrás."),
   ("quote", "El vidrio no se ilumina. Se le dibujan los bordes."),
  ]),
  dict(id="texturas", h="Texturas: cremas, polvos y labiales", toc="Las texturas", blocks=[
   ("p", "En cosmética, la textura vende tanto como el empaque. Un swatch de crema, un polvo compacto quebrado o un labial con su marca de uso cuentan cómo se siente el producto. Se fotografían de cerca, con luz rasante que haga visibles los relieves."),
   ("list", ["<strong>El empaque cerrado</strong>, limpio, para la tienda.",
             "<strong>Abierto</strong>, mostrando el producto.",
             "<strong>La textura</strong>: swatch, gota, polvo.",
             "<strong>El color en piel</strong>, si es maquillaje.",
             "<strong>En uso</strong>, en modelo."]),
  ]),
  dict(id="en-modelo", h="El producto en la piel", toc="En modelo", blocks=[
   ("p", "La foto de belleza en modelo muestra lo que el producto promete: el labial puesto, la piel después de la crema, el perfume como gesto. Pide luz amplia y suave, maquillaje cuidado y un retoque que respete la piel real."),
   ("pair", "g0a3507", "g0a3507a", "Un frasco de perfume rojo en manos de la modelo y junto a los labios."),
   ("img", "g0a3513b", "Retrato de belleza: la piel y el detalle del arete."),
   ("cta", "¿Tienes una marca de belleza?", "Cuéntame qué productos son y si necesitas también fotos en modelo. Te armo la propuesta.", "Cotizar mi marca"),
  ]),
  dict(id="color", h="Fondo y color", toc="Fondo y color", blocks=[
   ("p", "Las marcas de belleza suelen tener una paleta muy definida, y el fondo puede ser parte de ella. En el estudio hay blanco, rojo, rosado, verde y celeste. Un perfume rojo sobre rojo o una crema sobre rosado arman una imagen de marca reconocible."),
   ("pair", "g0a7646", "mg-6651", "Fondos rosados: el color como parte de la identidad."),
  ]),
  dict(id="precio", h="Lo que cuesta", blocks=[
   ("prices",),
   ("p", "El producto en estudio entra en los paquetes. Con modelo y maquillaje se cotiza a medida. Más en " + a("/fotografia-de-perfumes-y-cosmeticos/", "fotografía de perfumes y cosméticos") + " y " + a("/fotografia-de-belleza/", "fotografía de belleza") + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cómo se fotografía un perfume?", "Se dibujan los bordes del vidrio con luz y se ilumina el líquido, muchas veces desde atrás, para que brille. El metal de la tapa se controla como en joyería."),
  ("¿Qué fotos necesita una marca de cosméticos?", "El empaque cerrado, abierto, la textura del producto, el color en piel si es maquillaje y el producto en uso en modelo."),
  ("¿Cuánto cuesta fotografiar productos de belleza?", "En estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son. Con modelo y maquillaje se cotiza a medida."),
 ],
 related=["/fotografia-de-perfumes-y-cosmeticos/", "/fotografia-de-belleza/", "/articulos/fondo-blanco-packshot-o-lifestyle/"],
 cats=[MODA, PROD],
 end=("Que se vea lo que no se puede oler.", "Cuéntame qué productos tienes y te propongo cómo fotografiarlos."),
),

# 63 --------------------------------------------------------------------------
dict(path="/articulos/fotografia-automotriz-en-movimiento/", kind="article", date=D,
 rooms=["motion"],
 kicker="Artículo · Automotriz", about=["Fotografía automotriz", "Fotografía de motos"],
 h1="Fotografía automotriz: autos y motos en movimiento",
 title="Fotografía automotriz: autos y motos en movimiento",
 desc="Cómo se fotografía un vehículo en movimiento y en estudio: barrido, rolling shot, reflejos de carrocería, detalles y video, con motos en estudio.",
 lead="Un vehículo se vende por cómo se ve quieto y por cómo se siente en marcha. Te explico las dos maneras de fotografiarlo, con lo que he hecho en estudio con motos.",
 hero="triumph-34", card="stark-side", hero_btn="Cotizar fotos de vehículos",
 aside="Motos y vehículos en estudio o en locación, a medida.",
 sections=[
  dict(id="dos-caminos", h="Quieto o en marcha", toc="Dos caminos", blocks=[
   ("p", "Hay dos grandes maneras de fotografiar un vehículo. <strong>En estudio</strong>, quieto, donde la luz dibuja cada línea de la carrocería como si fuera una escultura. <strong>En movimiento</strong>, en carretera, donde el fondo corre y el vehículo transmite velocidad. Una campaña completa suele tener las dos."),
   ("pair", "triumph-34", "triumph-front", "Una moto en estudio, en tres cuartos y de frente."),
  ]),
  dict(id="estudio", h="En estudio: la carrocería como escultura", toc="En estudio", blocks=[
   ("p", "Una carrocería pintada o un tanque cromado reflejan todo, igual que una joya pero cien veces más grande. Por eso la luz de vehículos usa fuentes enormes, que al reflejarse forman líneas largas y limpias que siguen las curvas. Las zonas que deben quedar oscuras se cuidan tanto como las brillantes."),
   ("img", "stark-side", "Una moto eléctrica de perfil sobre negro: la forma, dibujada con luz."),
   ("quote", "Un vehículo en estudio es una joya de doscientos kilos."),
  ]),
  dict(id="movimiento", h="En movimiento: barrido y rolling shot", toc="En movimiento", blocks=[
   ("steps", [("Barrido", "Desde un punto fijo, la cámara sigue al vehículo con una velocidad de obturación lenta. El vehículo queda nítido y el fondo se convierte en líneas."),
              ("Rolling shot", "Desde otro vehículo que va a la par, a la misma velocidad. Las ruedas giran, el fondo corre y la foto se siente en carretera."),
              ("Detalle en marcha", "La rueda girando, el escape, el piloto. Fragmentos que cuentan velocidad.")]),
   ("p", "Las fotos en movimiento se hacen en carreteras o pistas con permisos, con conductor y con todas las medidas de seguridad. Se planifican por la luz: temprano en la mañana o al final de la tarde."),
   ("cta", "¿Lanzas un modelo nuevo?", "Cuéntame qué vehículo es y si lo necesitas en estudio, en ruta o ambos. Te propongo la producción.", "Hablar de mi lanzamiento"),
  ]),
  dict(id="detalles", h="Los detalles venden la ingeniería", toc="Los detalles", blocks=[
   ("p", "El que compra una moto o un auto quiere ver de qué está hecho: el motor, la suspensión, los mandos, las costuras del asiento. Esas fotos de detalle son las que más se comparten entre aficionados."),
   ("pair", "mg-2348", "mg-2270", "El motor y la horquilla de una moto eléctrica, en detalle."),
  ]),
  dict(id="video", h="Y en video", toc="Video", blocks=[
   ("p", "Un vehículo pide video: el sonido del motor, la luz recorriendo la carrocería, la salida. Si las fotos y el video se planifican juntos, se aprovecha la misma producción."),
   ("video", "film-triumph", "Video de la Triumph Speed Twin 1200, de la sala Films."),
   ("p", "Más en " + a("/fotografia-automotriz/", "fotografía automotriz") + ", " + a("/fotografia-de-motos/", "fotografía de motos") + " y " + VIDEO + ". Las producciones de vehículos se cotizan a medida."),
  ]),
 ],
 faq=[
  ("¿Cómo se fotografía un auto en movimiento?", "Con barrido desde un punto fijo o con rolling shot desde otro vehículo a la par, usando una velocidad de obturación lenta para que el fondo corra y el vehículo quede nítido."),
  ("¿Qué es un rolling shot?", "Una foto de un vehículo en marcha tomada desde otro vehículo que va a la misma velocidad. Las ruedas y el fondo transmiten movimiento."),
  ("¿Se pueden fotografiar motos en estudio?", "Sí. En estudio la luz dibuja cada línea y se controlan los reflejos del tanque y el cromo."),
  ("¿Cuánto cuesta una sesión de fotografía automotriz?", "Se cotiza a medida según el vehículo, si es en estudio o en ruta, y si lleva video."),
 ],
 related=["/fotografia-automotriz/", "/articulos/como-hacer-un-video-comercial-de-producto/", "/fotografia-publicitaria/"],
 cats=[MOTO, VID],
 end=("Tu vehículo, quieto y en marcha.", "Cuéntame qué quieres mostrar y te propongo la producción."),
),

# 64 --------------------------------------------------------------------------
dict(path="/articulos/formatos-de-video-para-redes-sociales/", kind="article", date=D,
 rooms=["moving-image"],
 kicker="Artículo · Video", about=["Video para redes sociales", "Formatos de video"],
 h1="Formatos de video para redes sociales",
 title="Formatos de video para redes sociales: guía rápida",
 desc="Qué formato de video usar en cada red: vertical 9:16, 4:5, cuadrado 1:1 y horizontal 16:9. Cómo grabar una vez y exportar para todas las plataformas.",
 lead="El mismo video puede verse enorme en una red y diminuto en otra, solo por el formato. Esta es la guía corta para grabar una vez y que funcione en todas partes.",
 hero="stark-front", card="triumph-front", hero_btn="Cotizar video para redes",
 aside="Video para redes, cotizado a medida.",
 sections=[
  dict(id="los-formatos", h="Los cuatro formatos", toc="Los formatos", blocks=[
   ("facts", [("9:16", "vertical: reels, historias, TikTok, shorts"), ("4:5", "vertical corto: feed de Instagram y Facebook"), ("1:1", "cuadrado: feed y algunos anuncios"), ("16:9", "horizontal: YouTube, web, pantallas")]),
   ("p", "En el celular, el vertical ocupa toda la pantalla y por eso domina en redes. El horizontal sigue siendo el de la web, YouTube y las presentaciones. Los formatos intermedios (4:5 y cuadrado) se usan en el feed y en anuncios."),
  ]),
  dict(id="grabar-una-vez", h="Grabar una vez, exportar varias", toc="Grabar una vez", blocks=[
   ("p", "La clave es pensar en los recortes antes de grabar. Si se graba en horizontal dejando aire alrededor del producto, de ahí se puede sacar un vertical sin cortar lo importante. O al revés: se planifica cada toma con su versión vertical en mente."),
   ("steps", [("Define los formatos", "Antes de cotizar: ¿vertical, horizontal o los dos?"),
              ("Encuadra con margen", "El producto al centro, con espacio para recortar."),
              ("Zona segura", "En vertical, los textos y botones de la app tapan arriba y abajo. Lo importante va al centro."),
              ("Exporta cada versión", "Con su propio corte y ritmo, no solo recortada.")]),
   ("quote", "Un buen video vertical no es un horizontal recortado. Se piensa vertical desde la toma."),
  ]),
  dict(id="duracion", h="La duración", toc="La duración", blocks=[
   ("p", "Las plataformas cambian sus límites con frecuencia, así que más útil que una cifra es una regla: los primeros segundos deciden si alguien se queda. Arranca con la toma más fuerte, no con el logo. Y ten versiones cortas para anuncios y una más completa para la web o YouTube."),
   ("pair", "mg-2366", "stark-front", "Un detalle para abrir y el plano completo para cerrar."),
   ("cta", "¿Necesitas video para tus redes?", "Dime en qué plataformas publicas y cuántas piezas al mes. Te propongo cómo grabarlas.", "Cotizar mi video"),
  ]),
  dict(id="sonido", h="Sonido y subtítulos", toc="Sonido", blocks=[
   ("p", "Mucha gente ve videos sin sonido. Si hay alguien hablando, los subtítulos no son opcionales. Si es un video de producto, la imagen tiene que contarlo todo sola, y el sonido es un premio para quien lo activa: el clic de un reloj, un motor, una lata que se abre."),
   ("video", "film-handbags-1", "Video de carteras: la historia se entiende sin sonido."),
  ]),
  dict(id="siguiente", h="Siguiente paso", toc="Siguiente paso", blocks=[
   ("p", "Cómo se arma un video de producto, en " + a("/articulos/como-hacer-un-video-comercial-de-producto/", "cómo hacer un video comercial de un producto") + ". Lo que cuesta, en " + a("/articulos/cuanto-cuesta-un-video-publicitario/", "cuánto cuesta un video publicitario") + ". Y el servicio, en " + a("/video-para-redes-sociales/", "video para redes sociales") + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Qué formato de video es mejor para Instagram?", "Vertical 9:16 para reels e historias, y 4:5 para el feed."),
  ("¿Qué formato de video usa TikTok?", "Vertical 9:16, a pantalla completa."),
  ("¿Puedo usar el mismo video en todas las redes?", "Sí, si se graba pensando en los recortes: el producto al centro y con margen. Lo ideal es exportar cada versión con su propio corte."),
  ("¿Qué es la zona segura en un video vertical?", "El área central que no tapan los textos, botones y nombre de usuario de la app. Lo importante debe ir ahí."),
 ],
 related=["/video-para-redes-sociales/", "/articulos/como-hacer-un-video-comercial-de-producto/", "/articulos/cuanto-cuesta-un-video-publicitario/"],
 cats=[VID],
 end=("Un rodaje, todos los formatos.", "Cuéntame dónde publicas y te digo cómo grabarlo."),
),

# 66 --------------------------------------------------------------------------
dict(path="/articulos/fondos-para-fotografia-de-producto/", kind="article", date=D,
 rooms=["objects"],
 kicker="Artículo · Técnica", about=["Fotografía de producto", "Fondos fotográficos"],
 h1="Fondos para fotografía de producto",
 title="Fondos para fotografía de producto: cuál elegir | Sebas Bregni",
 desc="Qué fondo usar para fotos de producto: blanco, negro, de color, texturas y superficies. Para qué sirve cada uno y cómo elegir el de tu marca.",
 lead="El fondo es lo que más ocupa en una foto de producto, y aun así se elige al final. Esta guía te ayuda a escogerlo con intención: blanco, negro, color o textura.",
 hero="mg-1991", card="mg-1864", hero_btn="Elegir mi fondo",
 aside="Cinco fondos en estudio, sin costo extra por cambiar.",
 sections=[
  dict(id="blanco", h="Blanco: el estándar", toc="Blanco", blocks=[
   ("p", "Es el de las tiendas en línea y los marketplaces. No distrae, hace que todos los productos se vean como una familia y se integra con cualquier página. Bien hecho, el blanco es blanco de verdad, sin grises ni sombras sucias."),
   ("img", "g0a3428", "Fondo blanco: el producto solo, sin distracciones."),
  ]),
  dict(id="negro", h="Negro: drama y lujo", toc="Negro", blocks=[
   ("p", "El negro hace que la luz sea la protagonista. Es el fondo de la joyería, los relojes, el metal y los perfumes: los bordes brillan, el resto desaparece. Pide más control, porque cualquier reflejo de más se nota."),
   ("pair", "citizen-1", "g0a3455", "Fondo negro: el metal y las gotas se dibujan con luz."),
  ]),
  dict(id="color", h="Color: identidad de marca", toc="Color", blocks=[
   ("p", "Un fondo de color hace que tus fotos se reconozcan antes de leer tu nombre. Funciona mejor cuando dialoga con el producto: tono sobre tono para algo elegante, contraste para algo que salte en el feed."),
   ("pair", "mg-1864", "mg-1965", "Azul y verde: el mismo tipo de producto, dos identidades."),
   ("p", "En mi estudio hay cinco fondos: <strong>blanco, rojo, rosado, verde y celeste</strong>. Cambiar entre ellos durante la sesión no tiene costo."),
   ("cta", "¿Qué color va con tu marca?", "Mándame tu logo o tu paleta y te digo cuál de los cinco fondos le queda mejor a tu producto.", "Elegir mi fondo"),
  ]),
  dict(id="superficies", h="Superficies y texturas", toc="Superficies", blocks=[
   ("p", "Madera, mármol, lino, piedra, papel. Las superficies cuentan dónde vive el producto y le dan calidez. Son el lenguaje del bodegón y de la comida. La regla: que la textura acompañe, que no compita."),
   ("pair", "mg-6168", "mg-6033", "Madera bajo un florero y tabla bajo los tacos."),
   ("quote", "El fondo es lo que más ocupa en la foto. Elígelo primero, no al final."),
  ]),
  dict(id="elegir", h="Cómo elegir", toc="Cómo elegir", blocks=[
   ("steps", [("¿Dónde se va a usar?", "Tienda y marketplace: blanco. Redes y campaña: color o textura."),
              ("¿De qué está hecho el producto?", "Metal y vidrio lucen en negro. Lo colorido, en blanco o en un color que contraste."),
              ("¿Cuál es tu paleta?", "Un fondo que repita el color de tu marca hace la serie reconocible."),
              ("¿Vas a tener muchas fotos?", "Elige uno o dos fondos y mantenlos. La consistencia vale más que la variedad.")]),
   ("p", "Más sobre el fondo blanco en " + a("/fotografia-de-producto/fondo-blanco/", "fotografía de producto en fondo blanco") + " y sobre tipos de foto en " + a("/articulos/fondo-blanco-packshot-o-lifestyle/", "fondo blanco, packshot o lifestyle") + "."),
  ]),
 ],
 faq=[
  ("¿Qué fondo es mejor para fotos de producto?", "Blanco para tiendas en línea y marketplaces; negro para joyería, relojes y metal; color para campañas y redes; texturas para bodegón y comida."),
  ("¿Qué fondos tiene tu estudio?", "Cinco: blanco, rojo, rosado, verde y celeste. Cambiar entre ellos no tiene costo extra."),
  ("¿Fondo blanco o de color para Instagram?", "Para Instagram suele funcionar mejor un color propio de la marca, que haga las fotos reconocibles en el feed."),
 ],
 related=["/articulos/fondo-blanco-packshot-o-lifestyle/", "/fotografia-de-producto/fondo-blanco/", "/articulos/fotos-de-producto-con-celular/"],
 cats=[PROD, JOY],
 end=("Cinco fondos, tu producto.", "Cuéntame qué vendes y te recomiendo el fondo."),
),

# 67 --------------------------------------------------------------------------
dict(path="/articulos/caja-de-luz-para-fotografia-de-producto/", kind="article", date=D,
 rooms=["objects"],
 kicker="Artículo · Hazlo tú", about=["Caja de luz", "Fotografía de producto"],
 h1="Caja de luz para fotografía de producto",
 title="Caja de luz para fotografía de producto: ¿vale la pena?",
 desc="Qué es una caja de luz para fotos de producto, para qué sirve, sus límites con productos grandes o brillantes y cómo armar una casera.",
 lead="Es lo primero que compra quien empieza a fotografiar sus productos. Sirve, pero no para todo. Te cuento qué hace bien, dónde se queda corta y cómo sacarle provecho.",
 hero="g0a3428", card="mg-1965", hero_btn="Cotizar en estudio",
 aside="Lo que una caja de luz no resuelve, en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="que-es", h="Qué es una caja de luz", toc="Qué es", blocks=[
   ("p", "Es un cubo de tela blanca translúcida con luces por fuera o por dentro, y un fondo curvo adentro. La tela difumina la luz y la reparte por todos lados, así el producto queda iluminado de forma pareja y casi sin sombras. Para objetos pequeños sobre fondo blanco, es una solución rápida y barata."),
   ("quote", "Una caja de luz quita las sombras. El problema es que a veces las sombras son lo que da forma."),
  ]),
  dict(id="bien", h="Lo que hace bien", toc="Lo que hace bien", blocks=[
   ("list", ["Productos <strong>pequeños y mates</strong>: cosmética en empaque, accesorios, bisutería sencilla.",
             "<strong>Fondo blanco</strong> parejo para tiendas en línea.",
             "Fotos <strong>consistentes</strong> si siempre usas la misma caja, la misma posición y la misma luz.",
             "Trabajo rápido cuando tienes muchos productos parecidos."]),
   ("img", "g0a3428", "Un producto sobre blanco: lo que una caja de luz intenta lograr."),
  ]),
  dict(id="limites", h="Dónde se queda corta", toc="Sus límites", blocks=[
   ("steps", [("Lo que brilla", "En metal y vidrio, la caja se refleja entera: el producto se ve plano o con costuras de tela en el reflejo."),
              ("Lo grande", "Si no cabe, no hay caja. Ropa, calzado, muebles y vehículos necesitan otro sistema."),
              ("El carácter", "La luz pareja aplana. Un producto con textura o relieve pierde volumen."),
              ("El color", "Muchas cajas baratas traen luces que tiñen de verde o amarillo, y cuesta corregirlo.")]),
   ("pair", "citizen-3", "g0a3455", "Metal y gotas: superficies que piden luz controlada, no luz pareja."),
   ("cta", "¿Tu producto brilla o no cabe en la caja?", "Es justo lo que se resuelve en estudio. Cuéntame qué es y te digo cómo lo fotografiaría.", "Preguntar por mi producto"),
  ]),
  dict(id="casera", h="Cómo armar una casera", toc="Una casera", blocks=[
   ("p", "Una caja de cartón, tres ventanas recortadas, papel de mantequilla o tela blanca delgada sobre las ventanas y una cartulina blanca curvada adentro. Pon la caja junto a una ventana grande o usa dos lámparas del mismo tipo de foco a los lados. Funciona igual que una comprada para empezar."),
   ("p", "Y si usas el celular, sigue los pasos de " + a("/articulos/fotos-de-producto-con-celular/", "cómo tomarle fotos a un producto con celular") + "."),
  ]),
  dict(id="estudio", h="La diferencia en estudio", toc="En estudio", blocks=[
   ("p", "En estudio la luz no es pareja por defecto: se coloca dónde hace falta. Una luz grande para el brillo continuo del metal, una tarjeta negra para definir un borde, un punto para que destelle una piedra. Es lo que convierte un objeto en un producto que se desea."),
   ("pair", "mg-1864", "mg-1991", "Luz dirigida y fondos de color: lo que una caja de luz no da."),
   ("prices",),
   ("p", "Detalle completo en " + PPROD + "."),
  ]),
 ],
 faq=[
  ("¿Sirve una caja de luz para fotografía de producto?", "Sí, para productos pequeños y mates sobre fondo blanco. Se queda corta con metal, vidrio, productos grandes o cuando quieres más carácter."),
  ("¿Cómo hacer una caja de luz casera?", "Con una caja de cartón con ventanas cubiertas de papel de mantequilla o tela blanca, una cartulina curvada adentro y luz de ventana o dos lámparas iguales."),
  ("¿Por qué mis productos brillantes se ven mal en la caja de luz?", "Porque el metal y el vidrio reflejan la caja entera. Necesitan luz controlada y tarjetas negras para tener forma."),
 ],
 related=["/articulos/fotos-de-producto-con-celular/", "/articulos/fondos-para-fotografia-de-producto/", "/articulos/que-es-la-fotografia-de-producto/"],
 cats=[PROD],
 end=("Cuando la caja ya no alcance.", "Mándame una foto de tu producto y te digo cómo lo haría en estudio."),
),

# 68 --------------------------------------------------------------------------
dict(path="/articulos/regla-de-tercios-en-fotografia/", kind="article", date=D,
 rooms=["people", "food", "nature"],
 kicker="Artículo · Composición", about=["Regla de tercios", "Composición fotográfica"],
 h1="La regla de tercios, con fotos reales",
 title="La regla de tercios en fotografía, con fotos reales",
 desc="Qué es la regla de tercios, cómo se usa en fotografía de producto, comida, retrato y paisaje, y cuándo conviene romperla, explicado con fotos reales.",
 lead="Es la primera regla de composición que se aprende y la que más se rompe. Te la explico con fotos de mi trabajo: dónde la uso, dónde no y por qué.",
 hero="mg-1381", card="g0a2060", hero_btn="Ver la galería",
 aside="Composición pensada para cada uso, en estudio o locación.",
 sections=[
  dict(id="que-es", h="Qué es", toc="Qué es", blocks=[
   ("p", "Imagina dos líneas horizontales y dos verticales que dividen la foto en nueve partes iguales. La regla de tercios dice que los elementos importantes funcionan mejor sobre esas líneas o en sus cruces que justo en el centro. El resultado suele sentirse más natural y con más movimiento."),
   ("p", "La mayoría de celulares tiene una opción de cuadrícula que dibuja esas líneas en pantalla. Actívala; ayuda mucho al principio."),
  ]),
  dict(id="paisaje", h="En paisaje: el horizonte", toc="Paisaje", blocks=[
   ("p", "El uso más clásico: el horizonte no va al centro. Si el cielo es lo interesante, el horizonte baja al tercio inferior; si lo interesante es el suelo o el agua, sube al superior. En esta terraza frente al lago, la mesa ocupa la parte baja y el volcán respira arriba."),
   ("img", "mg-1381", "Desayuno frente al lago de Atitlán: la mesa abajo, el paisaje arriba."),
  ]),
  dict(id="retrato", h="En retrato: los ojos y el aire", toc="Retrato", blocks=[
   ("p", "En retrato, los ojos suelen ir sobre la línea del tercio superior. Y cuando la persona mira hacia un lado, se le deja espacio en esa dirección: \"aire\" para que la mirada tenga adónde ir."),
   ("pair", "mg-1150", "mg-1947", "Perfil con espacio hacia donde mira y un gesto que sigue al humo."),
   ("quote", "Deja espacio hacia donde mira la persona. La foto respira."),
  ]),
  dict(id="naturaleza", h="En naturaleza y producto", toc="Naturaleza y producto", blocks=[
   ("p", "Un insecto sobre una hoja, ubicado en un tercio, deja ver el entorno y cuenta dónde vive. En producto, un bodegón con el objeto principal desplazado deja lugar para flores, sombras o texto de un anuncio."),
   ("pair", "g0a2060", "mg-6318", "Un saltamontes sobre la hoja y un bodegón con espacio."),
   ("cta", "¿Necesitas fotos con espacio para texto?", "Para anuncios y banners, la composición se planifica antes. Cuéntame dónde va a salir la foto.", "Cotizar mis fotos"),
  ]),
  dict(id="romperla", h="Cuándo romperla", toc="Cuándo romperla", blocks=[
   ("p", "La regla es un punto de partida, no una ley. El centro funciona perfecto cuando hay simetría, cuando el producto es el héroe absoluto o cuando se busca una imagen frontal y contundente. La mayoría de packshots para tienda van centrados, y está bien: ahí la claridad importa más que la tensión."),
   ("pair", "triumph-front", "g0a3428", "Una moto de frente y un producto centrado: el centro también tiene fuerza."),
   ("p", "Si te interesa la composición, sigue con " + a("/articulos/planos-fotograficos-en-publicidad/", "los planos fotográficos más usados en publicidad") + " y " + a("/articulos/tipos-de-fotografia/", "los tipos de fotografía") + "."),
  ]),
 ],
 faq=[
  ("¿Qué es la regla de tercios en fotografía?", "Dividir la imagen con dos líneas horizontales y dos verticales en nueve partes, y colocar los elementos importantes sobre esas líneas o sus cruces en lugar del centro."),
  ("¿Cómo activar la cuadrícula en el celular?", "En la configuración de la cámara de casi todos los celulares hay una opción de cuadrícula que dibuja las líneas de tercios."),
  ("¿Cuándo no usar la regla de tercios?", "Cuando hay simetría, cuando el producto debe ser el héroe absoluto o en fotos de catálogo, donde centrar da claridad."),
 ],
 related=["/articulos/planos-fotograficos-en-publicidad/", "/articulos/tipos-de-fotografia/", "/articulos/fotos-de-producto-con-celular/"],
 cats=[MODA, FOOD, NAT, PROD],
 end=("La composición también es luz.", "Si quieres fotos pensadas para cada uso, escríbeme."),
),

# 69 --------------------------------------------------------------------------
dict(path="/articulos/tipos-de-fotografia/", kind="article", date=D,
 rooms=["objects", "people", "food", "nature", "weddings"],
 kicker="Artículo · Guía rápida", about=["Tipos de fotografía", "Fotografía comercial"],
 h1="Tipos de fotografía: guía rápida",
 title="Tipos de fotografía: guía rápida con ejemplos reales",
 desc="Los principales tipos de fotografía explicados en corto: producto, publicitaria, moda, belleza, gastronómica, retrato, naturaleza, bodas, automotriz y video.",
 lead="Producto, moda, comida, retrato, naturaleza, bodas. Cada tipo de fotografía tiene sus reglas y su oficio. Esta es la guía corta, con un ejemplo real de cada uno.",
 hero="g0a7646", card="mg-1864", hero_btn="Ver la galería",
 aside="Fotografía comercial en Guatemala: producto, moda, comida y más.",
 sections=[
  dict(id="comercial", h="Fotografía comercial", toc="Comercial", blocks=[
   ("steps", [("De producto", "Mostrar y vender un objeto: fondo blanco, color, bodegón, detalle. " + a("/fotografia-de-producto/", "Ver producto") + "."),
              ("Publicitaria", "La foto de una campaña, pensada para un anuncio, una valla o una pauta. " + a("/fotografia-publicitaria/", "Ver publicitaria") + "."),
              ("De joyería y relojes", "Macro y control de reflejos. " + a("/fotografia-de-joyeria-y-relojes/", "Ver joyería") + "."),
              ("Para e-commerce", "Series consistentes para tiendas en línea. " + a("/fotografia-para-ecommerce/", "Ver e-commerce") + ".")]),
   ("pair", "mg-1864", "g0a0187", "Producto en estudio y joyería en bodegón."),
  ]),
  dict(id="personas", h="Fotografía de personas", toc="Personas", blocks=[
   ("steps", [("Moda", "La ropa en movimiento: catálogo, lookbook, campaña. " + a("/fotografia-de-moda/", "Ver moda") + "."),
              ("Belleza", "La piel, el maquillaje, el producto en el rostro."),
              ("Retrato", "La persona: su carácter, su gesto. Del retrato corporativo al artístico."),
              ("Editorial", "Fotos que cuentan una historia para una revista o una marca.")]),
   ("pair", "g0a7646", "mg-1123", "Moda sobre rosado y retrato en blanco y negro."),
  ]),
  dict(id="gastronomica", h="Fotografía gastronómica", toc="Gastronómica", blocks=[
   ("p", "Comida y bebida para menús, delivery, redes y empaques. Pide rapidez, porque los platos duran poco frente a la cámara, y luz que respete el color. Lo explico en " + a("/articulos/que-es-la-fotografia-gastronomica/", "qué es la fotografía gastronómica") + "."),
   ("img", "g0a7916", "Pizza al horno de leña, vista cenital."),
   ("cta", "¿Qué tipo de foto necesita tu marca?", "Cuéntame qué vendes. Te digo qué tipo de fotografía te conviene y cuánto cuesta.", "Pedir recomendación"),
  ]),
  dict(id="naturaleza-y-eventos", h="Naturaleza, bodas y eventos", toc="Naturaleza y bodas", blocks=[
   ("p", "La <strong>fotografía de naturaleza</strong> exige paciencia y, a menudo, macro: insectos, reptiles, plantas. La <strong>de bodas</strong> es documental y emocional: no se repite nada. La <strong>de mascotas</strong> combina retrato con mucha paciencia."),
   ("pair", "img-8813", "0g0a5155", "Una víbora verde en macro y los novios entre flores."),
  ]),
  dict(id="movimiento", h="Automotriz y video", toc="Automotriz y video", blocks=[
   ("p", "La <strong>fotografía automotriz</strong> trata un vehículo como escultura en estudio o como velocidad en carretera. Y el <strong>video comercial</strong> extiende todo lo anterior al movimiento: producto, moda, comida o lugar en reels y films."),
   ("pair", "triumph-34", "stark-side", "Dos motos en estudio."),
   ("p", "Más en " + a("/fotografia-de-motos/", "fotografía de motos") + " y " + VIDEO + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuáles son los tipos de fotografía?", "Los más comunes son de producto, publicitaria, moda, belleza, retrato, editorial, gastronómica, naturaleza, bodas, mascotas, automotriz y video comercial."),
  ("¿Qué es la fotografía comercial?", "La que se hace para vender algo: producto, publicidad, e-commerce, moda, comida. Se planifica según dónde se va a usar."),
  ("¿Qué tipo de fotografía necesita mi negocio?", "Depende de lo que vendes y dónde: producto para tiendas, gastronómica para restaurantes, moda para marcas de ropa, publicitaria para campañas."),
 ],
 related=["/articulos/que-es-la-fotografia-de-producto/", "/articulos/que-es-la-fotografia-gastronomica/", "/fotografia-publicitaria/"],
 cats=[PROD, JOY, FOOD, MODA, PETS, NAT, BODAS, MOTO, VID],
 end=("Cada tipo, su luz.", "Cuéntame qué necesitas fotografiar y te digo cómo lo haría."),
),

# 70 --------------------------------------------------------------------------
dict(path="/articulos/planos-fotograficos-en-publicidad/", kind="article", date=D,
 rooms=["people", "objects", "moving-image"],
 kicker="Artículo · Composición", about=["Planos fotográficos", "Fotografía publicitaria"],
 h1="Los planos fotográficos más usados en publicidad",
 title="Planos fotográficos más usados en publicidad, con ejemplos",
 desc="Plano general, americano, medio, primer plano, detalle, cenital y contrapicado: qué muestra cada plano y para qué se usa en publicidad, con fotos reales.",
 lead="El plano decide qué ve el cliente y qué se queda fuera. Estos son los que más uso en campañas de producto, moda y comida, con un ejemplo de cada uno.",
 hero="cover-models", card="g0a0005", hero_btn="Cotizar una campaña",
 aside="Campañas de producto, moda y comida, en estudio o locación.",
 sections=[
  dict(id="por-distancia", h="Por distancia", toc="Por distancia", blocks=[
   ("steps", [("Plano general o entero", "La persona o el producto completo, con aire alrededor. Muestra el todo: el look, la forma, el lugar."),
              ("Plano americano", "De las rodillas hacia arriba. Muy usado en moda: se ve la prenda y la actitud."),
              ("Plano medio", "De la cintura hacia arriba. Para blusas, accesorios y retrato."),
              ("Primer plano", "El rostro o el producto ocupando el cuadro. Emoción y presencia."),
              ("Plano detalle", "Un fragmento: una costura, un grabado, una gota. Donde se ve la calidad.")]),
   ("pair", "cover-models", "g0a5085", "Plano entero y plano medio con accesorio."),
  ]),
  dict(id="detalle", h="El plano detalle, el que más vende", toc="El detalle", blocks=[
   ("p", "En publicidad, el plano detalle hace el trabajo de las manos: es lo que el cliente haría si pudiera tocar el producto. Una esfera de reloj, la textura de una masa, el brillo de una lata. Casi toda campaña necesita al menos uno."),
   ("pair", "g0a0005", "g0a7955", "La esfera de un reloj y la masa entre las manos."),
   ("quote", "El plano detalle hace el trabajo de las manos del cliente."),
  ]),
  dict(id="por-angulo", h="Por ángulo", toc="Por ángulo", blocks=[
   ("list", ["<strong>Cenital</strong>: desde arriba. Comida, flat lay, mesas.",
             "<strong>Normal</strong>: a la altura de los ojos o del producto. Neutral y honesto.",
             "<strong>Contrapicado</strong>: desde abajo. Da poder y presencia a una persona o a un vehículo.",
             "<strong>Picado</strong>: desde arriba en diagonal. Hace ver más pequeño o más cercano.",
             "<strong>Tres cuartos</strong>: el producto girado. Muestra frente y lado a la vez; el favorito para vehículos."]),
   ("pair", "g0a7916", "triumph-34", "Cenital para la pizza y tres cuartos para la moto."),
   ("cta", "¿Planeas una campaña?", "Te armo la lista de planos según dónde se va a publicar cada foto.", "Planear mi campaña"),
  ]),
  dict(id="como-elegir", h="Cómo elegir el plano", toc="Cómo elegir", blocks=[
   ("p", "Primero, dónde va a vivir la foto. Un banner horizontal pide un plano abierto con aire para texto; una historia vertical, un plano más cerrado. Después, qué tiene que entender el cliente: la forma (general), el uso (medio) o la calidad (detalle). Una buena serie de producto combina los tres."),
   ("p", "Sobre composición: " + a("/articulos/regla-de-tercios-en-fotografia/", "la regla de tercios, con fotos reales") + ". Sobre campañas: " + PUB + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuáles son los planos fotográficos?", "Por distancia: general o entero, americano, medio, primer plano y detalle. Por ángulo: cenital, normal, picado, contrapicado y tres cuartos."),
  ("¿Qué plano se usa más en publicidad?", "Depende del producto, pero casi toda campaña combina un plano general, uno medio o de uso y un plano detalle."),
  ("¿Qué es el plano americano?", "Encuadra a la persona de las rodillas hacia arriba. Es muy usado en moda."),
  ("¿Qué es un plano cenital?", "Una toma desde arriba, perpendicular al suelo o a la mesa. Muy usada en comida y flat lay."),
 ],
 related=["/articulos/regla-de-tercios-en-fotografia/", "/articulos/glosario-de-fotografia-publicitaria/", "/fotografia-publicitaria/"],
 cats=[MODA, PROD, FOOD, VID],
 end=("Cada plano, con una razón.", "Cuéntame tu campaña y te propongo la lista de planos."),
),

# 73 --------------------------------------------------------------------------
dict(path="/articulos/glosario-de-fotografia-publicitaria/", kind="article", date=D,
 rooms=["objects", "people"],
 kicker="Artículo · Glosario", about=["Glosario de fotografía", "Fotografía publicitaria"],
 h1="Glosario: términos que piden las agencias",
 title="Glosario de fotografía publicitaria: términos de agencia",
 desc="Packshot, still life, key visual, moodboard, brief, retoque, RAW, resolución, sangrado, cenital y más: los términos que usan agencias y fotógrafos, explicados.",
 lead="Si alguna vez te llegó un brief lleno de palabras que no entendiste, este glosario es para ti. Los términos que más se usan entre agencias, marcas y fotógrafos, en una línea cada uno.",
 hero="mg-6168", card="g0a3455", hero_btn="Pedir cotización",
 aside="Trabajo con marcas directas y con agencias.",
 sections=[
  dict(id="proyecto", h="Del proyecto", toc="El proyecto", blocks=[
   ("list", ["<strong>Brief</strong>: el documento que explica qué se necesita, para quién, dónde se publica y para cuándo.",
             "<strong>Moodboard</strong>: un tablero de imágenes de referencia que muestra el estilo buscado.",
             "<strong>Key visual (KV)</strong>: la imagen principal de una campaña, de la que salen las demás piezas.",
             "<strong>Shot list</strong>: la lista de tomas que hay que lograr en la sesión.",
             "<strong>Preproducción</strong>: todo lo que se organiza antes de disparar: locación, modelos, utilería, horarios.",
             "<strong>Call sheet</strong>: la hoja con horarios, direcciones y contactos del día de rodaje."]),
   ("quote", "Un buen brief ahorra más tiempo que cualquier cámara."),
  ]),
  dict(id="tipos-de-foto", h="De tipos de foto", toc="Tipos de foto", blocks=[
   ("list", ["<strong>Packshot</strong>: el producto solo, completo y limpio, casi siempre sobre fondo blanco.",
             "<strong>Still life o bodegón</strong>: el producto en una composición con objetos o texturas.",
             "<strong>Lifestyle</strong>: el producto en uso o en su contexto real.",
             "<strong>Flat lay</strong>: objetos acomodados sobre una superficie, fotografiados desde arriba.",
             "<strong>Cenital</strong>: toma desde arriba, perpendicular.",
             "<strong>Hero shot</strong>: la toma principal del producto, la más cuidada."]),
   ("pair", "g0a3428", "mg-6168", "Packshot y bodegón."),
  ]),
  dict(id="luz", h="De luz", toc="La luz", blocks=[
   ("list", ["<strong>Clave alta</strong>: imagen luminosa, con predominio de blancos.",
             "<strong>Clave baja</strong>: imagen oscura, con predominio de negros y luz dramática.",
             "<strong>Luz dura y luz suave</strong>: sombras marcadas o sombras difusas, según el tamaño de la fuente.",
             "<strong>Contraluz</strong>: la luz viene de atrás del sujeto.",
             "<strong>Rebote</strong>: superficie que devuelve luz para suavizar sombras.",
             "<strong>Bandera o tarjeta negra</strong>: superficie que bloquea luz o define bordes en reflejos."]),
   ("pair", "mg-1151", "g0a3455", "Clave baja en retrato y luz dura en un producto."),
   ("cta", "¿Tienes un brief listo?", "Mándamelo así como está. Te respondo con propuesta, preguntas y precio.", "Enviar mi brief"),
  ]),
  dict(id="entrega", h="De entrega", toc="La entrega", blocks=[
   ("list", ["<strong>RAW</strong>: el archivo crudo de la cámara, sin procesar. Yo no lo entrego: entrego JPG trabajados.",
             "<strong>JPG en alta resolución</strong>: el archivo final, listo para usar e imprimir.",
             "<strong>Retoque de color</strong>: el ajuste para que el color sea fiel y la serie consistente.",
             "<strong>Retoque avanzado</strong>: limpieza, composiciones, cambios de fondo.",
             "<strong>Ronda de cambios</strong>: cada vez que el cliente pide ajustes. En mi caso, dos incluidas y las extra se cotizan aparte.",
             "<strong>Sangrado (bleed)</strong>: margen extra que pide la imprenta para cortar sin bordes blancos.",
             "<strong>Aspect ratio</strong>: la proporción de la imagen: 1:1, 4:5, 9:16, 16:9."]),
  ]),
  dict(id="derechos", h="De derechos", toc="Derechos", blocks=[
   ("list", ["<strong>Licencia de uso</strong>: el permiso para usar las fotos en ciertos medios, tiempo y territorio.",
             "<strong>Exclusividad</strong>: el fotógrafo no puede licenciar esas fotos a otros.",
             "<strong>Model release</strong>: la autorización de una persona para usar su imagen comercialmente.",
             "<strong>Buyout</strong>: compra amplia de derechos de uso, normalmente por más medios y más tiempo."]),
   ("p", "Explicado con más calma en " + a("/articulos/derechos-de-uso-de-fotos-comerciales/", "derechos de uso de fotos comerciales") + ". Y cómo se trabaja con agencias, en " + a("/articulos/agencia-o-fotografo-directo/", "agencia o fotógrafo directo") + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Qué es un packshot?", "La foto del producto solo, completo y limpio, casi siempre sobre fondo blanco."),
  ("¿Qué es un key visual?", "La imagen principal de una campaña, de la que se derivan las demás piezas."),
  ("¿Qué es un moodboard?", "Un tablero de imágenes de referencia que muestra el estilo, la luz y el color que se buscan."),
  ("¿Qué es un archivo RAW?", "El archivo crudo de la cámara, sin procesar. En mi estudio se entregan JPG en alta resolución con el color trabajado, sin RAW."),
  ("¿Qué es clave baja en fotografía?", "Una imagen con predominio de tonos oscuros y luz dramática."),
 ],
 related=["/articulos/agencia-o-fotografo-directo/", "/articulos/planos-fotograficos-en-publicidad/", "/articulos/derechos-de-uso-de-fotos-comerciales/"],
 cats=[PROD, MODA, VID],
 end=("Hablemos el mismo idioma.", "Mándame tu brief o tu idea, con las palabras que tengas."),
),

# 74 --------------------------------------------------------------------------
dict(path="/articulos/black-friday-fotos-para-e-commerce/", kind="article", date=D,
 rooms=["objects"],
 kicker="Artículo · Temporadas", about=["Black Friday", "Fotografía para e-commerce", "Calendario de campañas"],
 h1="Black Friday: fotos listas para tu tienda en línea",
 title="Black Friday: fotos de producto listas para tu e-commerce",
 desc="Cómo preparar las fotos de producto para Black Friday: cuándo hacer la sesión, qué tomas necesitan las ofertas, versiones para anuncios y cómo reutilizarlas.",
 lead="En Black Friday todas las tiendas gritan descuento al mismo tiempo. Las que se ven mejor son las que llegaron con fotos listas, no las que improvisaron la semana anterior.",
 hero="coke-red", card="mg-1991", hero_btn="Reservar mi sesión",
 aside="Fotos de producto para tu campaña, con cotización según tu proyecto.",
 sections=[
  dict(id="cuando", h="Cuándo hacer las fotos", toc="Cuándo", blocks=[
   ("p", "Black Friday cae a finales de noviembre, justo antes de la temporada de Navidad. Si las fotos se hacen en octubre, sirven para las dos campañas: primero las ofertas, después los regalos. Dejarlo para noviembre significa competir por fecha con todas las demás marcas."),
   ("steps", [("Inicios de octubre", "Elegir los productos que van en oferta y pedir cotización."),
              ("Octubre", "Sesión de fotos, selección y retoque."),
              ("Inicios de noviembre", "Fichas actualizadas, anuncios armados, correos programados."),
              ("Black Friday", "Solo cambiar precios y publicar.")]),
   ("quote", "El día del descuento no es día de fotos. Es día de vender."),
  ]),
  dict(id="que-fotos", h="Qué fotos necesitan las ofertas", toc="Qué fotos", blocks=[
   ("list", ["<strong>Packshot limpio</strong> de cada producto en oferta, para la ficha y los listados.",
             "<strong>Versiones con espacio</strong> a un lado o arriba para poner el porcentaje de descuento.",
             "<strong>Combos y sets</strong>, si vas a vender paquetes.",
             "<strong>Vertical</strong> para historias y reels con la cuenta regresiva.",
             "<strong>Un fondo de color</strong> para que tu campaña se distinga del resto del feed."]),
   ("pair", "g0a3428", "coke-red", "La ficha en blanco y la pieza de campaña en rojo."),
   ("cta", "¿Tu tienda llega con fotos a Black Friday?", "Mándame la lista de productos en oferta. Te digo cuántas fotos necesitas y hasta qué fecha alcanzamos.", "Reservar mi sesión"),
  ]),
  dict(id="espacio", h="Deja espacio para el texto", toc="Espacio para texto", blocks=[
   ("p", "Una foto perfecta puede no servir para un anuncio si el producto ocupa todo el cuadro. El diseñador necesita dónde poner \"-30%\" sin tapar nada. Por eso, para campañas de oferta, hago versiones con el producto desplazado y aire alrededor."),
   ("pair", "mg-1864", "mg-1991", "Fondos de color con aire alrededor del producto."),
  ]),
  dict(id="reutilizar", h="Fotos que sirven después", toc="Reutilizar", blocks=[
   ("p", "La sesión de Black Friday no se tira en diciembre. Las fotos limpias quedan en la tienda todo el año, y las de color sirven para la siguiente campaña. Lo que caduca es el texto del descuento, no la foto. Por eso conviene que el descuento se ponga en diseño, no en la foto."),
   ("p", "Para la temporada siguiente: " + a("/articulos/fotos-de-producto-para-navidad/", "fotos de producto para Navidad") + ". Y para lo básico de cualquier tienda: " + a("/articulos/fotos-para-tienda-en-linea/", "fotos para tienda en línea que venden") + "."),
  ]),
  dict(id="precio", h="Lo que cuesta", blocks=[
   ("prices",),
   ("p", "Para una campaña con varios productos, conviene hacer todas las fotos en una sola sesión. Más en " + ECOM + "."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuándo hacer las fotos para Black Friday?", "En octubre, para tener las fichas y los anuncios listos a inicios de noviembre y reutilizar las fotos en Navidad."),
  ("¿Qué fotos necesita una tienda para Black Friday?", "Packshots limpios de cada producto en oferta, versiones con espacio para el descuento, combos, formato vertical y un fondo de color de campaña."),
  ("¿Pongo el descuento en la foto?", "Mejor en diseño, encima de la foto. Así la foto sigue sirviendo cuando termina la oferta."),
  ("¿Cuánto cuestan las fotos de producto para una campaña?", "Se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son."),
 ],
 related=["/articulos/fotos-de-producto-para-navidad/", "/articulos/fotos-para-tienda-en-linea/", "/fotografia-para-ecommerce/"],
 cats=[PROD, MODA],
 end=("Llega a noviembre con las fotos hechas.", "Mándame tus productos en oferta y armamos la sesión en octubre."),
),

# 75 --------------------------------------------------------------------------
dict(path="/articulos/san-valentin-joyeria-y-restaurantes/", kind="article", date=D,
 rooms=["jewelry", "food"],
 kicker="Artículo · Temporadas", about=["San Valentín", "Fotografía de joyería", "Fotografía gastronómica"],
 h1="San Valentín para joyería y restaurantes",
 title="Fotos para San Valentín: joyerías y restaurantes",
 desc="Cómo preparar las fotos de San Valentín (14 de febrero) para joyerías y restaurantes: cuándo hacer la sesión, qué tomas, qué tono y cómo evitar el cliché.",
 lead="El 14 de febrero llega rápido después de Navidad, y por eso muchas marcas lo improvisan. Para joyerías y restaurantes es de las fechas que más venden. Así se prepara con tiempo.",
 hero="0g0a3431", card="mg-5954", hero_btn="Planear mi campaña",
 aside="Joyería en estudio y restaurantes, con cotización según tu proyecto.",
 sections=[
  dict(id="cuando", h="El calendario apretado", toc="El calendario", blocks=[
   ("p", "Entre las fiestas de fin de año y el 14 de febrero hay pocas semanas, y enero se va rápido. Lo ideal es dejar las fotos de San Valentín hechas antes de que termine enero, para publicar desde inicios de febrero. Si ya tienes fotos de Navidad con buen material, algunas tomas limpias pueden reutilizarse."),
   ("steps", [("Diciembre", "Decidir productos, menú especial o promoción."),
              ("Enero", "Sesión de fotos y retoque."),
              ("Inicios de febrero", "Publicar, pautar, reservaciones abiertas."),
              ("14 de febrero", "Vender, no fotografiar.")]),
   ("quote", "San Valentín se fotografía en enero."),
  ]),
  dict(id="tono", h="Romántico sin cliché", toc="El tono", blocks=[
   ("p", "Corazones rojos, pétalos y peluches: todas las campañas se parecen. Lo que destaca suele ser más sobrio: luz cálida, un rojo bien usado, flores reales, una mesa para dos. El romanticismo está en la luz, no en los adornos."),
   ("pair", "0g0a3431", "g0a0177", "Un anillo junto a rosas blancas y un dije sobre flores: romántico sin exceso."),
  ]),
  dict(id="joyeria", h="Para joyerías", toc="Joyerías", blocks=[
   ("list", ["<strong>La pieza en su estuche</strong>, lista para regalar.",
             "<strong>Parejas de piezas</strong>: anillos, pulseras, relojes para dos.",
             "<strong>Bodegón con flores</strong> y fondo rojo o rosado.",
             "<strong>Puesta en modelo</strong>, con un gesto cercano.",
             "<strong>Detalle</strong> del grabado o la piedra."]),
   ("p", "Cómo se fotografía cada pieza, en " + a("/articulos/como-se-fotografia-la-joyeria/", "cómo se fotografía la joyería") + ". Y si la campaña sigue hasta mayo, en " + a("/articulos/campana-dia-de-la-madre/", "Día de la Madre") + "."),
   ("cta", "¿Tu joyería ya tiene fotos para febrero?", "Cuéntame qué piezas quieres destacar. Te propongo fondo, luz y fecha.", "Planear mi campaña"),
  ]),
  dict(id="restaurantes", h="Para restaurantes", toc="Restaurantes", blocks=[
   ("p", "La gente reserva para San Valentín con días o semanas de anticipación, y elige por las fotos: la mesa para dos, el ambiente de noche, el menú especial, el postre, el brindis. Esas fotos tienen que estar publicadas antes de que la gente empiece a buscar dónde ir."),
   ("pair", "mg-5954", "mg-1055", "Una copa en la barra y un postre: la noche y el final de la cena."),
   ("p", "Cómo se organiza una sesión en tu local: " + a("/articulos/fotos-para-menu-de-restaurante/", "fotos para el menú de tu restaurante") + " y " + REST + "."),
  ]),
  dict(id="precio", h="Lo que cuesta", blocks=[
   ("prices",),
   ("p", "Las piezas de joyería en estudio entran en los paquetes. Las sesiones en restaurante o con modelo se cotizan a medida."),
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
  ]),
 ],
 faq=[
  ("¿Cuándo hacer las fotos de San Valentín?", "En enero, para publicar desde inicios de febrero."),
  ("¿Qué fotos necesita una joyería para San Valentín?", "La pieza en su estuche, parejas de piezas, bodegón con flores, la pieza en modelo y el detalle."),
  ("¿Qué fotos necesita un restaurante para San Valentín?", "La mesa para dos, el ambiente de noche, el menú especial, el postre y el brindis, publicadas antes de que la gente empiece a reservar."),
  ("¿Cuánto cuesta una sesión de joyería para San Valentín?", "En estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son. Restaurantes y modelo, a medida."),
 ],
 related=["/articulos/como-se-fotografia-la-joyeria/", "/articulos/campana-dia-de-la-madre/", "/articulos/fotos-para-menu-de-restaurante/"],
 cats=[JOY, FOOD],
 end=("Febrero empieza en enero.", "Cuéntame qué quieres vender el 14 y armamos la sesión a tiempo."),
),

]


# Enlaces a páginas que todavía no existen (artículos o servicios): se dejan como texto hasta que se publiquen,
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
    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ok = lambda p: p in known or os.path.exists(os.path.join(root, p.strip("/"), "index.html")) and not p.startswith("/articulos/")
    pat = re.compile(r'<a href="(/[^"#]+/)">(.*?)</a>')
    fix = lambda s: pat.sub(lambda m: m.group(0) if ok(m.group(1)) else m.group(2), s)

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
