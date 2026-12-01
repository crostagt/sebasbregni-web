"""Long-form copy for the 9 portfolio category pages (/fotografia-de-producto/, etc.).

Rendered by seo_build.page(): gallery on top (the photos lead), then this guide with the
reading index, quotes, CTAs and FAQ (same blocks as seo_guides.py). Same rules as seo_content.py:
never invent clients, figures, years or testimonials. Prices only the real studio packages.
Brands in the photos (Citizen, Triumph, Stark) are portfolio projects, not confirmed clients.
`related` lists candidate guides in order; the first 3 that exist are shown, so pages built
later by other batches appear on their own. Inline <a> links only to pages that already exist.
"""

IG = '<a href="https://www.instagram.com/sebasbregni_photography/" rel="noopener">Instagram</a>'

CATX = {

# --- Producto: "fotografía de producto guatemala" (P1) -------------------------------------
"objects": dict(
 kicker="Servicio · Estudio en Guatemala", serviceType="Fotografía de producto", offers=True,
 hero_btn="Cotizar fotos de producto", guide_h="Fotografía de producto, explicada por quien la hace",
 aside="Sesión de producto en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="para-que", h="Para qué sirve una buena foto de producto", toc="Para qué sirve", blocks=[
   ("p", "Tu producto puede ser el mejor de la góndola y aun así perder en Instagram por una foto plana. La fotografía de producto existe para eso: para que alguien que nunca lo ha tenido en la mano entienda <strong>qué es, de qué está hecho y por qué lo quiere</strong>."),
   ("p", "Una misma sesión en estudio puede darte la foto de la ficha de tu <a href=\"/fotografia-para-ecommerce/\">tienda en línea</a>, la del anuncio, la del catálogo y la del post. Lo que cambia es el fondo, el encuadre y la luz que armo para cada una."),
   ("quote", "Una buena foto de producto se paga una vez y trabaja todos los días."),
  ]),
  dict(id="luz", h="Luz, reflejo, textura y color", toc="Cómo la ilumino", blocks=[
   ("p", "Cada material pide su luz. Una lata fría necesita un reflejo largo y gotas que se vean heladas. Un dispositivo negro necesita bordes de luz para que no se pierda en la sombra. Un florero de vidrio necesita que la luz lo atraviese. Por eso no trabajo con una caja de luz fija: armo la luz para tu producto."),
   ("list", ["<strong>Reflejo controlado</strong> en metal, vidrio y plástico brillante.",
             "<strong>Textura</strong> que se pueda casi tocar: tela, madera, papel, cerámica.",
             "<strong>Color fiel</strong>, para que lo que llega a casa del cliente sea lo que vio en la foto.",
             "<strong>Retoque de color</strong> en cada foto entregada."]),
   ("pair", "g0a3455", "mg-6168", "Una lata con gotas y un bodegón con vidrio: dos materiales, dos luces distintas."),
  ]),
  dict(id="fondos", h="Cinco fondos en el estudio", toc="Fondos y estilos", blocks=[
   ("p", "En el estudio hay cinco fondos: <strong>blanco, rojo, rosado, verde y celeste</strong>. El blanco es el de siempre para e-commerce y marketplaces. Los de color sirven para campañas y redes, cuando la foto tiene que parar el scroll. Si dudas entre uno y otro, lee <a href=\"/articulos/fondo-blanco-packshot-o-lifestyle/\">fondo blanco, packshot o lifestyle</a>."),
   ("facts", [("5", "fondos: blanco, rojo, rosado, verde y celeste"), ("1", "foto final = una foto, sin importar el fondo")]),
   ("p", "También hago <strong>bodegón o still life</strong>: el producto acompañado de objetos, flores o materiales que cuentan algo de la marca. Y si tu marca tiene mascota, la <a href=\"/fotografia-de-producto/con-mascotas/\">foto de producto con mascota</a> va incluida en los paquetes."),
   ("cta", "¿Qué fondo le queda a tu producto?", "Mándame una foto con el celular y te digo qué fondo y qué luz le funcionan.", "Pedir recomendación"),
  ]),
  dict(id="precios", h="Cuánto cuesta la fotografía de producto", toc="Precio", blocks=[
   ("p", "No publico precios: la sesión de producto en estudio se cotiza según el proyecto. Esto es lo que la define:"),
   ("prices",),
   ("p", "Anticipo del 50% para reservar, dos rondas de cambios incluidas (desde la tercera, se cotizan aparte) y entrega en JPG de alta resolución por Google Drive, sin RAW. El detalle completo está en <a href=\"/fotografia-de-producto/precios/\">precios de fotografía de producto</a>, y de qué depende el precio en <a href=\"/articulos/cuanto-cuesta-la-fotografia-de-producto/\">cuánto cuesta la fotografía de producto</a>."),
   ("quote", "Pagas por fotos terminadas, no por horas en el estudio."),
  ]),
  dict(id="sesion", h="Cómo es una sesión", toc="La sesión, paso a paso", blocks=[
   ("p", "La versión larga, con cada paso explicado, está en <a href=\"/articulos/sesion-de-producto-en-estudio-paso-a-paso/\">sesión de producto en estudio, paso a paso</a>."),
   ("steps", [("Me cuentas qué necesitas", "Producto, número de fotos, dónde las vas a usar y para cuándo. Por el <a href=\"/#contact\">formulario</a> o por " + IG + "."),
              ("Cotización y fecha", "Te confirmo paquete, fondos y fecha. Con el 50% de anticipo la fecha queda apartada."),
              ("Sesión en estudio", "Traes tus productos limpios y listos. Armo la luz para cada uno."),
              ("Selección y retoque de color", "Eliges las tomas y retoco el color de cada foto final."),
              ("Entrega", "JPG en alta resolución por Google Drive, listos para tu tienda, catálogo o redes.")]),
   ("cta", "Tus productos, con la luz que merecen.", "Dime cuántas fotos necesitas y te confirmo fecha y fondo.", "Reservar mi sesión"),
  ]),
 ],
 faq=[
  ("¿Cuánto cuesta la fotografía de producto en Guatemala?", "En mi estudio, la sesión se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son. Incluye retoque de color y entrega por Google Drive."),
  ("¿Qué incluye la sesión de fotografía de producto?", "Producto en estudio, producto con mascota si lo necesitas, retoque de color, manejo básico de la mascota y entrega en JPG de alta resolución por Google Drive."),
  ("¿Puedo elegir el color del fondo?", "Sí. Hay cinco fondos: blanco, rojo, rosado, verde y celeste. Cambiar de fondo no cuesta extra."),
  ("¿Hacen fotos de producto con fondo blanco para tienda en línea?", "Sí, es de lo que más se pide. Fondo blanco limpio, con la misma luz en todo el catálogo. Más detalle en <a href=\"/fotografia-para-ecommerce/\">fotografía para e-commerce</a>."),
  ("¿Entregan los archivos RAW?", "No. Se entregan JPG de alta resolución con el color trabajado."),
  ("¿Cuántas rondas de cambios incluye?", "Dos. Desde la tercera, cada ronda se cotiza aparte."),
 ],
 related=["/fotografia-de-producto/fondo-blanco/", "/articulos/cuanto-cuesta-la-fotografia-de-producto/", "/fotografia-de-producto/precios/", "/articulos/fotos-para-tienda-en-linea/", "/fotografia-para-ecommerce/",
          "/articulos/que-es-la-fotografia-de-producto/", "/articulos/como-elegir-fotografo-de-producto/"],
 end=("Tus productos, con la luz que merecen.", "Elige 5, 10 o 15 fotos. Te confirmo fecha y fondo en un mensaje."),
),

# --- Joyería: "fotógrafo de joyería guatemala" (ya #1: se suma, no se quita) -----------------
"jewelry": dict(
 kicker="Servicio · Joyería y relojes", serviceType="Fotografía de joyería y relojes",
 hero_btn="Cotizar fotos de joyería", guide_h="Cómo se fotografía la joyería y los relojes",
 aside="Joyería en estudio, con cotización según tu proyecto.",
 sections=[
  dict(id="lo-dificil", h="Por qué la joyería es lo más difícil de fotografiar", toc="Lo difícil", blocks=[
   ("p", "Una joya es pequeña, brilla y refleja todo lo que tiene enfrente, incluida la cámara. Un anillo de plata puede salir gris, un diamante puede salir apagado y un reloj puede mostrar el estudio entero en el cristal. Por eso la fotografía de joyería es un trabajo de <strong>control de reflejos</strong> más que de disparar. Lo explico paso a paso en <a href=\"/articulos/como-se-fotografia-la-joyeria/\">cómo se fotografía la joyería</a>."),
   ("quote", "En joyería, la luz no ilumina la pieza: la dibuja."),
   ("p", "Mi trabajo es decidir qué refleja cada superficie. Una franja de luz larga sobre el metal, un fondo negro que da profundidad a una esfera, una sombra suave que despega la pieza del fondo."),
  ]),
  dict(id="macro", h="Macro y detalle", blocks=[
   ("p", "En una pieza de joyería el valor está en el detalle: el engaste, el pulido, el grabado, la textura de la esfera de un reloj. Con fotografía macro esos detalles se ven más grandes que en la mano, y eso es lo que justifica el precio de la pieza ante quien la compra en línea."),
   ("img", "g0a0005", "Esfera de un cronógrafo Citizen Eco-Drive en macro."),
   ("list", ["<strong>Anillos</strong>: de frente, de perfil y en ángulo para que se vea el engaste.",
             "<strong>Aretes y collares</strong>: en pareja o sobre un elemento que les dé escala.",
             "<strong>Relojes</strong>: esfera sin reflejos, perfil de la caja y detalle de la correa.",
             "<strong>Estuches y empaques</strong>, cuando la presentación es parte del regalo."]),
  ]),
  dict(id="relojes", h="Fotografía de relojes", toc="Relojes", blocks=[
   ("p", "Un reloj junta todo lo difícil: cristal, metal pulido, números pequeños y agujas que tienen que verse limpias. En el portafolio hay un proyecto con un cronógrafo <strong>Citizen Eco-Drive</strong>: vista lateral sobre negro, detalle de la esfera en macro y un video corto del mismo reloj."),
   ("pair", "citizen-1", "g0a3474", "Cronógrafo sobre negro y reloj en su estuche."),
   ("cta", "¿Tienes una colección nueva?", "Cuéntame cuántas piezas son y dónde las vas a publicar. Te digo cuántas fotos necesitas y cuánto cuesta.", "Cotizar mi colección"),
  ]),
  dict(id="campanas", h="Campañas de joyería: estudio, flores y modelo", toc="Campañas", blocks=[
   ("p", "La foto de catálogo muestra la pieza; la de campaña cuenta una historia. En el proyecto <strong>Ave del paraíso</strong>, aretes, pulsera y anillo están sobre las flores, que ponen el color y la escala. Otras veces la pieza va en un estuche de madera junto a rosas blancas, o puesta en una modelo para que se vea cómo cae."),
   ("pair", "g0a0187", "0g0a3431", "Joyería sobre ave del paraíso y anillo en estuche de madera con rosas."),
   ("quote", "La foto de catálogo vende la pieza. La de campaña vende el momento de regalarla."),
   ("p", "Las fechas fuertes de la joyería (Navidad, San Valentín, Día de la Madre) piden fotos listas con semanas de anticipación. Conviene reservar la sesión antes de que empiece la temporada."),
  ]),
  dict(id="precio", h="Precio y cómo reservar", toc="Precio", blocks=[
   ("p", "Las piezas fotografiadas en estudio entran en las sesiones de producto, que <strong>se cotizan según el número de piezas y fotos finales</strong>, con retoque de color y entrega por Google Drive. Una campaña con modelo, locación o video se cotiza a medida. En <a href=\"/precios/\">precios</a> explico de qué depende."),
   ("steps", [("Me escribes", "Cuántas piezas, qué tipo (anillos, relojes, collares) y para qué las necesitas."),
              ("Cotización", "Paquete o propuesta a medida, con la fecha."),
              ("Sesión y entrega", "Fotografío en estudio, retoco el color y te entrego en alta resolución.")]),
   ("cta", "Tus joyas, con el brillo que tienen en la mano.", "Mándame las piezas que quieres fotografiar y la fecha que tienes en mente.", "Pedir cotización"),
  ]),
 ],
 faq=[
  ("¿Cuánto cuesta la fotografía de joyería?", "Las piezas en estudio entran en los paquetes de producto, que se cotizan según el proyecto. Campañas con modelo o locación se cotizan a medida."),
  ("¿Cómo se fotografía la joyería para que brille sin reflejos?", "Controlando qué refleja cada superficie: franjas de luz sobre el metal, fondos que dan profundidad y la cámara fuera del reflejo. Es un trabajo de luz, no de filtro."),
  ("¿Fotografían relojes?", "Sí: esfera, perfil de la caja, correa y detalle macro. También video corto del reloj para redes."),
  ("¿Pueden fotografiar la joyería puesta en una modelo?", "Sí. Las sesiones con modelo se cotizan a medida porque incluyen a la modelo y, si hace falta, maquillaje."),
  ("¿Con cuánto tiempo hay que reservar para Navidad o San Valentín?", "Lo antes posible. Las fotos tienen que estar listas antes de que empiece la temporada, así que conviene reservar con semanas de anticipación."),
 ],
 related=["/fotografia-de-relojes/", "/articulos/como-se-fotografia-la-joyeria/", "/fotografia-de-producto/precios/",
          "/fotografia-publicitaria/", "/fotografia-para-ecommerce/"],
 end=("Tus joyas, con el brillo que tienen en la mano.", "Cuéntame cuántas piezas son y para cuándo las necesitas. Te respondo con precio y fecha."),
),

# --- Comida: "fotografía de comida guatemala" (P1) ----------------------------------------
"food": dict(
 kicker="Servicio · Restaurantes y hoteles", serviceType="Fotografía gastronómica",
 hero_btn="Cotizar fotos de comida", guide_h="Fotografía gastronómica para restaurantes y hoteles",
 aside="Fotos de comida en tu local. Se cotizan según platos y fotos finales.",
 sections=[
  dict(id="hambre", h="Una foto que dé hambre", toc="Por qué importa", blocks=[
   ("p", "Antes de probar tu comida, la gente la ve: en el menú, en Instagram, en Google Maps, en las apps de delivery. Si la foto es oscura o el plato se ve plano, el cliente pide otra cosa. La fotografía gastronómica tiene un solo trabajo: <strong>que den ganas de comerse la foto</strong>."),
   ("quote", "La comida se prueba con los ojos antes que con la boca."),
  ]),
  dict(id="del-huerto", h="Del huerto a la mesa", toc="Qué fotografío", blocks=[
   ("p", "No fotografío solo platos. Una historia de comida tiene más capítulos: el producto fresco, las manos que cocinan, el lugar, la mesa servida. En el proyecto del <strong>lago de Atitlán</strong> el proyecto va del huerto, con un cocinero cosechando, al desayuno servido frente al volcán."),
   ("pair", "mg-1788", "mg-1381", "El huerto y la mesa: cosecha y desayuno frente al lago de Atitlán."),
   ("list", ["<strong>Platos</strong>, de frente, en ángulo o cenitales, según cómo se vea mejor cada uno.",
             "<strong>Bebidas y postres</strong>, con movimiento: una salsa que cae, una copa servida.",
             "<strong>Proceso</strong>: la masa, el horno, las manos del chef.",
             "<strong>Ambiente</strong>: el salón, la terraza, la barra, los meseros sirviendo."]),
  ]),
  dict(id="restaurantes", h="Fotos para restaurantes y menús", toc="Restaurantes", blocks=[
   ("p", "Para un restaurante la sesión se hace en su cocina y con su luz, o con la que llevo. En el proyecto <strong>Horno de leña</strong> fotografié pizzas cenitales y el amasado, para que el cliente vea que la masa se hace ahí. En <strong>De noche</strong>, ceviche y tacos en la barra del restaurante."),
   ("pair", "g0a7916", "g0a7955", "Pizza margarita cenital y masa estirada a mano."),
   ("p", "Todo el detalle para restaurantes está en <a href=\"/fotografia-para-restaurantes/\">fotografía para restaurantes</a>, y cuánto cuestan y cómo se hacen las fotos del menú, en <a href=\"/articulos/fotos-para-menu-de-restaurante/\">fotos para el menú de tu restaurante</a>."),
   ("cta", "¿Tu menú necesita fotos nuevas?", "Dime cuántos platos son y dónde vas a usar las fotos. Te armo la cotización.", "Cotizar mi menú"),
  ]),
  dict(id="hoteles", h="Hoteles, terrazas y experiencias", toc="Hoteles", blocks=[
   ("p", "En un hotel la comida es parte de la experiencia que se vende: el desayuno en la terraza, el almuerzo junto a la piscina, la cena con vista. La foto tiene que mostrar el plato y también el lugar donde se come. Qué otras fotos necesita un hotel, lo explico en <a href=\"/articulos/fotografia-hotelera/\">fotografía hotelera</a>."),
   ("img", "mg-1584", "Plato de pollo con verduras y vino blanco junto a la piscina."),
   ("quote", "En un hotel no se vende el plato. Se vende dónde te lo comes."),
  ]),
  dict(id="precio", h="Cuánto cobra un fotógrafo de comida", toc="Precio", blocks=[
   ("p", "La fotografía de comida se cotiza a medida, porque depende de cuántos platos son, cuántas fotos finales necesitas, si la sesión es en tu local y si hay que fotografiar ambiente o personal. Lo que sí es fijo: pagas por <strong>fotos finales entregadas</strong>, con color trabajado, en JPG de alta resolución por Google Drive."),
   ("steps", [("Lista de platos", "Cuáles se fotografían y si hay bebidas o postres."),
              ("Uso de las fotos", "Menú impreso, delivery, redes, web o todo junto."),
              ("Lugar y horario", "En tu cocina, en un horario en que los platos puedan salir recién hechos."),
              ("Cotización", "Te mando el precio por el número de fotos finales.")]),
   ("p", "Para producto empacado (salsas, café, snacks) en estudio aplican los paquetes de <a href=\"/fotografia-de-producto/precios/\">fotografía de producto</a>, con cotización según tu proyecto."),
   ("cta", "Que tu comida se vea como sabe.", "Mándame la lista de platos y la fecha. Te respondo con un número.", "Pedir cotización"),
  ]),
 ],
 faq=[
  ("¿Cuánto cobra un fotógrafo de comida en Guatemala?", "Depende de cuántos platos y fotos finales necesitas y de si la sesión es en tu local. Se cotiza a medida. Producto empacado en estudio sigue los paquetes de producto, con cotización según tu proyecto."),
  ("¿La sesión se hace en mi restaurante?", "Sí, normalmente en tu cocina y tu salón, para que los platos salgan recién hechos y se vea el lugar."),
  ("¿Qué fotos necesita un restaurante?", "Los platos principales del menú, bebidas y postres, el ambiente del local y algunas de proceso o del equipo. Con eso cubres menú, delivery, Google y redes."),
  ("¿Incluyen food styling?", "Se habla al cotizar. Si el plato necesita estilismo especial, lo incluimos en la propuesta."),
  ("¿También hacen video de comida?", "Sí, reels y video corto para redes, junto a la sesión de fotos o aparte. Mira <a href=\"/video-comercial/\">video comercial</a>."),
 ],
 related=["/fotografia-para-restaurantes/", "/fotografia-de-hoteles/", "/articulos/fotografia-hotelera/", "/articulos/fotos-para-menu-de-restaurante/",
          "/fotografia-de-bebidas/", "/precios/", "/fotografia-publicitaria/"],
 end=("Que tu comida se vea como sabe.", "Cuéntame qué platos son y para cuándo. Te respondo con una cotización clara."),
),

# --- Moda: "fotógrafo de moda guatemala" (P1) ----------------------------------------------
"people": dict(
 kicker="Servicio · Moda, belleza y retrato", serviceType="Fotografía de moda",
 hero_btn="Cotizar una sesión de moda", guide_h="Fotografía de moda para marcas en Guatemala",
 aside="Sesiones de moda con modelo. Se cotizan según looks y fotos finales.",
 sections=[
  dict(id="ropa-que-se-mueve", h="Ropa que se mueve", toc="Moda para marcas", blocks=[
   ("p", "Una prenda colgada en un gancho no vende. Puesta en alguien, con movimiento y con la luz correcta, sí. Fotografío moda para <strong>marcas de ropa, accesorios y belleza</strong>: catálogo, campaña, e-commerce y editorial, casi siempre en estudio y con modelo."),
   ("quote", "La ropa se compra por cómo cae, no por cómo se ve doblada."),
   ("p", "Si tu marca vende en línea, empieza por <a href=\"/fotografia-para-marcas-de-ropa/\">fotografía para marcas de ropa</a>: ahí explico cuántas fotos pide cada prenda y cómo se organiza la sesión."),
  ]),
  dict(id="estilos", h="Estilos: del catálogo limpio al editorial", toc="Estilos", blocks=[
   ("p", "Cada proyecto del portafolio usa una luz distinta, porque cada marca pide algo distinto:"),
   ("list", ["<strong>Estudio limpio</strong>: fondo blanco o gris, la prenda se ve completa y con su color real. Ideal para catálogo y tienda.",
             "<strong>Color</strong>: vestido metálico sobre rosado, kimono sobre rojo. El fondo es parte de la campaña.",
             "<strong>Clave baja y blanco y negro</strong>: retrato con sombras, humo, textura. Para editoriales y marcas con carácter.",
             "<strong>Movimiento</strong>: una chaqueta lanzada al aire, el pelo con viento, la tela en el aire."]),
   ("pair", "g0a7646", "mg-1022", "Vestido metálico sobre rosado y chaqueta de cuero en movimiento."),
  ]),
  dict(id="belleza", h="Belleza y accesorios", toc="Belleza y accesorios", blocks=[
   ("p", "En belleza la piel, las uñas y el producto tienen que verse impecables y reales al mismo tiempo. En el proyecto <strong>Belleza</strong>, un frasco de perfume rojo junto a los labios y un arete dorado en medio rostro. En <strong>Carteras</strong>, bolsos en las manos de la modelo, para que se vea el tamaño y cómo se lleva."),
   ("pair", "g0a3507a", "g0a5085", "Perfume y uñas rojas; cartera roja con blazer negro."),
   ("cta", "¿Lanzas colección esta temporada?", "Cuéntame cuántos looks son, si ya tienes modelo y para cuándo necesitas las fotos.", "Cotizar mi colección"),
  ]),
  dict(id="retrato", h="Retrato y modelos", toc="Retrato", blocks=[
   ("p", "El retrato es la base de todo lo demás: saber dirigir a una persona frente a la cámara para que se vea natural. Hago retratos en estudio para marcas y para modelos que necesitan material para su book."),
   ("img", "mg-1949", "Hombre con sombrero y humo, retrato en clave baja."),
   ("quote", "Un buen retrato no se posa. Se conversa."),
  ]),
  dict(id="sesion", h="Cómo se organiza una sesión de moda", toc="La sesión", blocks=[
   ("steps", [("Brief", "Cuántos looks, para qué se usan (catálogo, campaña, redes) y qué estilo buscas."),
              ("Modelo, maquillaje y fondo", "Definimos quién modela, si hace falta maquillaje y en qué fondos."),
              ("Sesión en estudio", "Un look tras otro, con la luz armada para cada estilo."),
              ("Entrega", "JPG de alta resolución con color trabajado, por Google Drive.")]),
   ("p", "Una sesión de moda se cotiza a medida, porque depende del número de looks, de la modelo y del maquillaje. Si solo necesitas la prenda o el accesorio sin modelo, aplican los paquetes de <a href=\"/fotografia-de-producto/precios/\">producto en estudio</a>, con cotización según tu proyecto."),
   ("cta", "Tu colección, puesta en alguien.", "Mándame los looks y la fecha. Te respondo con propuesta y precio.", "Pedir cotización"),
  ]),
 ],
 faq=[
  ("¿Cuánto cobra un fotógrafo de moda en Guatemala?", "Una sesión de moda con modelo se cotiza a medida según looks, fotos finales, modelo y maquillaje. Prendas o accesorios sin modelo siguen los paquetes de producto, con cotización según tu proyecto."),
  ("¿Ustedes consiguen a la modelo?", "Se define en la cotización. Si tu marca ya tiene modelo, trabajamos con ella; si no, lo resolvemos dentro de la propuesta."),
  ("¿Hacen fotos de ropa para tienda en línea?", "Sí: fondo limpio, color real y el mismo encuadre en todas las prendas. Más detalle en <a href=\"/fotografia-para-marcas-de-ropa/\">fotografía para marcas de ropa</a>."),
  ("¿Hacen fotografía de belleza y cosméticos?", "Sí, con modelo o solo producto: perfumes, maquillaje y cuidado de la piel."),
  ("¿Hacen books para modelos?", "Sí, retratos en estudio en distintos estilos de luz. Se cotiza según el número de fotos y cambios de vestuario."),
 ],
 related=["/fotografia-para-marcas-de-ropa/", "/fotografia-de-belleza/", "/book-de-modelo/",
          "/fotografia-de-bolsos-y-accesorios/", "/fotografia-publicitaria/", "/precios/"],
 end=("Tu colección, puesta en alguien.", "Cuéntame cuántos looks son y para cuándo. Te respondo con una propuesta clara."),
),

# --- Video: "video comercial guatemala" (P1) -----------------------------------------------
"moving-image": dict(
 kicker="Servicio · Video para marcas", serviceType="Producción de video comercial",
 hero_btn="Cotizar un video", guide_h="Video comercial y reels para marcas",
 aside="Video comercial y reels. Se cotiza según duración, formatos y producción.",
 sections=[
  dict(id="por-que-video", h="Por qué tu marca necesita video", toc="Por qué video", blocks=[
   ("p", "Las redes premian lo que se mueve. Un reel de 20 segundos muestra cómo brilla un reloj al girar, cómo suena una moto al arrancar o cómo cae una tela, cosas que una foto solo puede sugerir. Por eso cada vez más marcas piden <strong>foto y video de la misma sesión</strong>."),
   ("quote", "La foto detiene el scroll. El video lo convierte en minutos de atención."),
  ]),
  dict(id="formatos", h="Formatos: vertical para redes, horizontal para la web", toc="Formatos", blocks=[
   ("p", "Los films del portafolio están en dos formatos. Los <strong>verticales</strong> (reloj, moto, editorial de moda, carteras) están hechos para Reels, TikTok e historias. Los <strong>horizontales</strong> (ambiente, cocina, selva y ruinas) funcionan en la web, en YouTube y en pantallas."),
   ("facts", [("9:16", "vertical para Reels, TikTok e historias"), ("16:9", "horizontal para web, YouTube y pantallas"), ("7", "films en el portafolio, arriba en esta página")]),
   ("p", "Si sabes desde el inicio dónde va a salir el video, se graba pensando en ese formato. Si no, se puede grabar para sacar las dos versiones."),
  ]),
  dict(id="que-hago", h="Qué tipo de video hago", toc="Tipos de video", blocks=[
   ("list", ["<strong>Producto</strong>: relojes, joyería, objetos, en estudio y con la misma luz de las fotos.",
             "<strong>Moda y accesorios</strong>: editoriales y carteras con modelo.",
             "<strong>Motos</strong>: la Triumph Speed Twin 1200 en estudio, en vertical.",
             "<strong>Comida y cocina</strong>: el proceso, las manos, el plato terminado.",
             "<strong>Lugar y ambiente</strong>: selva, lago y ruinas mayas; espacios que cuentan una marca."]),
   ("cta", "¿Necesitas reels para tu marca?", "Cuéntame qué producto quieres mostrar, cuántos videos y para qué redes.", "Cotizar mis reels"),
  ]),
  dict(id="foto-y-video", h="Foto y video en la misma sesión", toc="Foto + video", blocks=[
   ("p", "Hacer foto y video el mismo día ahorra montaje y asegura que todo se vea de la misma campaña: la misma luz, el mismo fondo, el mismo producto. Así están el reloj Citizen y la Triumph del portafolio: fotos fijas y un video corto del mismo proyecto."),
   ("pair", "citizen-1", "triumph-front", "Fotos del mismo proyecto que los videos del reloj y de la moto."),
   ("quote", "Misma luz, misma campaña: la foto y el video tienen que parecer hermanos."),
  ]),
  dict(id="precio", h="Cuánto cuesta un video comercial", toc="Precio", blocks=[
   ("p", "El video se cotiza a medida. El precio depende de cuatro cosas (más detalle en <a href=\"/articulos/cuanto-cuesta-un-video-publicitario/\">cuánto cuesta un video publicitario</a>):"),
   ("steps", [("Cuántos videos y de qué duración", "No es lo mismo un reel de 15 segundos que un film de un minuto y medio."),
              ("Formatos", "Vertical, horizontal o los dos."),
              ("Producción", "En estudio o en locación, con o sin modelo."),
              ("Si va junto a fotos", "Grabar el mismo día que la sesión de fotos aprovecha el montaje.")]),
   ("cta", "Hablemos de tu próximo video.", "Mándame la idea, aunque sea en una línea. Te respondo con propuesta y presupuesto.", "Pedir cotización"),
  ]),
 ],
 faq=[
  ("¿Cuánto cuesta un video comercial en Guatemala?", "Se cotiza a medida según número de videos, duración, formatos y producción (estudio o locación, con o sin modelo)."),
  ("¿Hacen reels para Instagram y TikTok?", "Sí, en vertical 9:16, como los del portafolio."),
  ("¿Pueden grabar video el mismo día de la sesión de fotos?", "Sí, y es lo que más conviene: se aprovecha el montaje de luz y todo se ve de la misma campaña."),
  ("¿Editan el video?", "Sí, se entrega listo para publicar en los formatos acordados."),
  ("¿Graban fuera del estudio?", "Sí, en locación: restaurantes, hoteles, exteriores. Se incluye en la cotización."),
 ],
 related=["/video-para-redes-sociales/", "/articulos/cuanto-cuesta-un-video-publicitario/", "/video-de-producto/",
          "/fotografia-publicitaria/", "/fotografia-para-restaurantes/", "/precios/"],
 end=("Hablemos de tu próximo video.", "Cuéntame qué quieres mostrar y dónde va a salir. Te respondo con una propuesta clara."),
),

# --- Motos y automotriz (P2) ---------------------------------------------------------------
"motion": dict(
 kicker="Servicio · Motos y automotriz", serviceType="Fotografía automotriz",
 hero_btn="Cotizar fotos de mi moto", guide_h="Motos iluminadas como escultura",
 aside="Motos y vehículos en estudio. Se cotiza según el vehículo y las fotos.",
 sections=[
  dict(id="escultura", h="Una máquina iluminada como escultura", toc="El enfoque", blocks=[
   ("p", "Una moto es metal pulido, pintura, goma, cromo y cables. Fotografiarla en la calle es fácil; hacer que se vea como en un catálogo de la marca es otra cosa. En estudio, sobre negro, cada línea del tanque y cada pieza del motor se dibujan con luz."),
   ("quote", "Sobre negro, la luz decide qué parte de la máquina existe."),
  ]),
  dict(id="proyectos", h="Dos motos, dos personalidades", toc="Los proyectos", blocks=[
   ("p", "En el portafolio hay dos proyectos. La <strong>Triumph Speed Twin 1200</strong>, clásica, con cromo y tanque brillante: tres cuartos, de frente y un video vertical. La <strong>Stark Varg</strong>, eléctrica y de enduro: perfil completo y detalles del manubrio, la horquilla y el motor eléctrico."),
   ("pair", "triumph-34", "stark-side", "Triumph Speed Twin 1200 y Stark Varg, en estudio sobre negro."),
   ("p", "Las marcas que aparecen en las fotos son proyectos del portafolio."),
  ]),
  dict(id="detalle", h="El detalle también vende", toc="Detalle", blocks=[
   ("p", "Quien compra una moto o un carro mira de cerca: el motor, los acabados, el tablero. Las fotos de detalle responden esas preguntas antes de la visita a la agencia."),
   ("pair", "mg-2348", "mg-2366", "Motor eléctrico y manubrio de la Stark Varg."),
   ("list", ["<strong>Tres cuartos y perfil</strong>: la foto principal del catálogo.",
             "<strong>Frente</strong>: carácter, faros, la cara de la máquina.",
             "<strong>Detalles</strong>: motor, horquilla, asiento, tablero, rines.",
             "<strong>Video vertical</strong> para redes, de la misma sesión."]),
   ("cta", "¿Tienes un modelo nuevo para lanzar?", "Cuéntame qué vehículo es, cuántas fotos necesitas y si quieres video.", "Cotizar la sesión"),
  ]),
  dict(id="para-quien", h="Para agencias, distribuidores y marcas", toc="Para quién", blocks=[
   ("p", "Este trabajo sirve a distribuidores de motos y autos, agencias, marcas de accesorios y equipo, y a quien quiere un retrato serio de su máquina. Las fotos funcionan para lanzamientos, catálogo, web y redes."),
   ("p", "El precio se cotiza a medida: depende del vehículo, de si se fotografía en estudio o en locación y de cuántas fotos y videos necesitas."),
   ("quote", "Una moto bien iluminada se vende antes de encenderla."),
   ("cta", "Tu máquina, como merece verse.", "Escríbeme el modelo y la fecha. Te respondo con propuesta y precio.", "Pedir cotización"),
  ]),
 ],
 faq=[
  ("¿Fotografían motos en estudio?", "Sí, sobre fondo negro y con luz armada para la moto: tres cuartos, perfil, frente y detalles."),
  ("¿También hacen fotografía de carros?", "Se cotiza según el vehículo y el lugar. Escríbeme el modelo y te digo cómo se puede hacer."),
  ("¿Cuánto cuesta una sesión de fotos de motos?", "Se cotiza a medida según el vehículo, el lugar y el número de fotos y videos."),
  ("¿Pueden hacer video de la moto el mismo día?", "Sí. Un video vertical, como el de la Triumph del portafolio."),
 ],
 related=["/fotografia-automotriz/", "/fotografia-publicitaria/", "/video-comercial/", "/precios/"],
 end=("Tu máquina, como merece verse.", "Cuéntame el modelo y para qué necesitas las fotos. Te respondo con una propuesta."),
),

# --- Mascotas (P2) -------------------------------------------------------------------------
"animals": dict(
 kicker="Servicio · Perros y gatos en estudio", serviceType="Fotografía de mascotas",
 hero_btn="Cotizar una sesión", guide_h="Fotografía de mascotas en estudio",
 aside="Producto con mascota incluido en la sesión de producto, con cotización según tu proyecto.",
 sections=[
  dict(id="paciencia", h="Paciencia, luz y expresiones reales", toc="Cómo trabajo", blocks=[
   ("p", "Un perro no posa y un gato menos. La foto sale cuando el animal está tranquilo, cuando confía en el lugar y cuando la luz ya está lista para el segundo exacto en que mira a la cámara. Por eso la sesión se hace sin prisa y con la luz armada antes de que entre la mascota."),
   ("quote", "Con mascotas no se dirige la foto. Se espera."),
  ]),
  dict(id="estilos", h="Fondo negro o fondo blanco", toc="Estilos", blocks=[
   ("p", "En el portafolio hay dos estilos. <strong>Perros sobre negro</strong>: retratos con carácter, donde la luz marca el pelo y la mirada. <strong>Gatitos sobre blanco</strong>: fotos limpias y alegres, con juego y movimiento."),
   ("pair", "g0a4282", "mg-9113", "Collie sonriendo sobre negro y gatito saltando sobre blanco."),
  ]),
  dict(id="marcas-pet", h="Para marcas de productos para mascotas", toc="Marcas pet", blocks=[
   ("p", "Una correa, un arnés o un juguete se venden mejor puestos en el animal. La <strong>foto de producto con mascota</strong> va incluida en los paquetes de producto en estudio, con manejo básico de la mascota. Lo explico en <a href=\"/fotografia-de-producto/con-mascotas/\">fotografía de producto con mascotas</a>."),
   ("img", "g0a8317", "Perro con arnés y correa rosados sobre fondo beige."),
   ("prices",),
   ("cta", "¿Tu marca tiene productos para mascotas?", "Cuéntame qué producto es y si tienes mascota para la sesión.", "Cotizar producto con mascota"),
  ]),
  dict(id="sesion", h="Cómo prepararte para la sesión", toc="Preparación", blocks=[
   ("steps", [("Trae a tu mascota cansada", "Un paseo antes de la sesión ayuda a que esté tranquila."),
              ("Trae sus premios y su juguete favorito", "Son la mejor forma de conseguir la mirada."),
              ("Bañada y cepillada", "En estudio se ve cada pelo."),
              ("Sin prisa", "Hacemos pausas cuando la mascota las necesita.")]),
   ("cta", "Tu mascota, como la ves tú.", "Escríbeme qué mascota es y qué fotos quieres. Te respondo con fecha y precio.", "Pedir cotización"),
  ]),
 ],
 faq=[
  ("¿Hacen sesiones de fotos de mascotas en estudio?", "Sí, perros y gatos en estudio, sobre fondo negro o blanco."),
  ("¿Cuánto cuesta una sesión de fotos de mascotas?", "La foto de producto con mascota va en la sesión de producto, que se cotiza según el proyecto: depende de cuántas fotos finales necesitas y de cuántos productos son. Las sesiones de retrato de mascotas se cotizan según las fotos que quieras."),
  ("¿Qué pasa si mi mascota está nerviosa?", "Vamos a su ritmo. Hacemos pausas, usamos premios y la luz ya está armada para no perder el momento."),
  ("¿Pueden fotografiar productos para mascotas puestos en el animal?", "Sí, es un servicio incluido en los paquetes de producto, con manejo básico de la mascota."),
 ],
 related=["/fotografia-de-producto/con-mascotas/", "/articulos/producto-con-mascota/", "/fotografia-de-producto/precios/", "/precios/"],
 end=("Tu mascota, como la ves tú.", "Cuéntame qué mascota es y qué fotos quieres. Te respondo con fecha y precio."),
),

# --- Bodas (P2; depende de la decisión "Archivo") ------------------------------------------
"weddings": dict(
 kicker="Servicio · Bodas en Guatemala", serviceType="Fotografía de bodas",
 hero_btn="Consultar mi fecha", guide_h="Fotografía de bodas, del vestido al primer baile",
 aside="Bodas en Guatemala. Se cotizan según la fecha, el lugar y la cobertura.",
 sections=[
  dict(id="historia", h="Una boda es una historia con capítulos", toc="La historia", blocks=[
   ("p", "Una boda no es un retrato de pareja. Es un día entero: los preparativos, los nervios, la ceremonia, los detalles que tardaron meses en elegirse y la fiesta. Fotografío ese día como lo que es, una historia, con la misma atención a la luz que pongo en una campaña."),
   ("quote", "Los detalles que tardaron meses en elegirse merecen más que una foto de pasada."),
  ]),
  dict(id="capitulos", h="Qué fotografío ese día", toc="Qué cubro", blocks=[
   ("list", ["<strong>Preparativos</strong>: el vestido, los anillos, la novia y el novio antes de salir.",
             "<strong>Retratos</strong>: la pareja, los padrinos, la familia.",
             "<strong>Detalles</strong>: iniciales, velas, mesas, flores, el menú.",
             "<strong>Ceremonia y fiesta</strong>: la entrada, el sí, el primer baile."]),
   ("pair", "0g0a3682", "0g0a5155", "El vestido colgado de un árbol y los novios entre flores."),
  ]),
  dict(id="estilo", h="Luz natural y mirada editorial", toc="El estilo", blocks=[
   ("p", "Vengo de la fotografía comercial y eso se nota en las bodas: encuadres limpios, color cuidado y retratos que podrían estar en una revista. Pero el día manda: no se repiten momentos ni se detiene la fiesta para una foto."),
   ("pair", "g0a5341", "0g0a4989", "Las iniciales de los novios y una mesa servida."),
   ("cta", "¿Ya tienen fecha?", "Escríbanme la fecha y el lugar de la boda. Les confirmo disponibilidad.", "Consultar disponibilidad"),
  ]),
  dict(id="precio", h="Cuánto cobra un fotógrafo de bodas", toc="Precio", blocks=[
   ("p", "Cada boda se cotiza según la fecha, el lugar y qué partes del día quieren cubrir. Escríbanme esos tres datos y les mando una propuesta clara."),
   ("quote", "Una boda se vive una vez. Las fotos se miran toda la vida."),
   ("cta", "Su boda, contada con luz.", "Cuéntenme la fecha, el lugar y lo que quieren cubrir. Les respondo con propuesta y precio.", "Pedir cotización"),
  ]),
 ],
 faq=[
  ("¿Cuánto cobra un fotógrafo de bodas en Guatemala?", "Depende de la fecha, el lugar y la cobertura del día. Escríbanme esos datos y les mando una cotización."),
  ("¿Con cuánto tiempo hay que reservar al fotógrafo de bodas?", "Lo antes posible, sobre todo en temporada alta. Escriban apenas tengan fecha y lugar."),
  ("¿Qué partes de la boda fotografían?", "Preparativos, retratos de pareja y familia, detalles, ceremonia y fiesta, según la cobertura que elijan."),
  ("¿Cómo se entregan las fotos?", "En alta resolución por Google Drive."),
 ],
 related=["/en/wedding-photographer-antigua/", "/precios/", "/articulos/cuanto-cuesta-un-fotografo-en-guatemala/"],
 end=("Su boda, contada con luz.", "Escríbanme la fecha y el lugar. Les confirmo disponibilidad y les mando una propuesta."),
),

# --- Naturaleza (P3; faltan los nombres de las especies) -----------------------------------
"nature": dict(
 kicker="Portafolio · Macro y fauna", serviceType="Fotografía de naturaleza y macro",
 hero_btn="Escribirme", guide_h="Fotografía de naturaleza y macro en Guatemala",
 aside="La misma luz de estudio, llevada a lo más pequeño.",
 sections=[
  dict(id="de-cerca", h="Lo pequeño, de cerca", toc="De cerca", blocks=[
   ("p", "La naturaleza de Guatemala está llena de cosas que nadie ve porque miden centímetros: una víbora verde enroscada en un helecho, un saltamontes que parece una hoja seca, una araña tejedora colgando de su hilo. La fotografía macro las vuelve del tamaño de un cartel."),
   ("quote", "La macro no agranda el animal. Agranda la atención."),
  ]),
  dict(id="serpientes", h="Serpientes", blocks=[
   ("p", "Víboras verdes sobre helechos y una culebra bejuquilla extendida sobre negro, de la cola a la cabeza. La bejuquilla es tan larga y tan delgada que la foto final se armó uniendo tres tomas, sin alterar ninguna."),
   ("img", "img-8820", "Ojo de una víbora verde en macro."),
  ]),
  dict(id="insectos", h="Insectos y arañas", toc="Insectos y arañas", blocks=[
   ("p", "Camuflaje en estado puro: el saltamontes hoja sobre una hoja seca, el insecto palo sobre la corteza. Y las arañas tejedoras, fotografiadas en su telaraña, de cerca, para que se vea cada pata."),
   ("pair", "g0a2055", "g0a4319", "Saltamontes hoja y araña tejedora en macro."),
  ]),
  dict(id="oficio", h="Lo que la naturaleza le enseña al estudio", toc="Oficio", blocks=[
   ("p", "Fotografiar un animal que no espera es buena escuela: obliga a tener la luz lista, a ser paciente y a ver el detalle. Es la misma disciplina que uso con la <a href=\"/fotografia-de-joyeria-y-relojes/\">joyería en macro</a> o con un producto pequeño en estudio."),
   ("cta", "¿Tienes un proyecto de naturaleza o macro?", "Escríbeme qué necesitas fotografiar y para qué. Lo vemos juntos.", "Escribirme"),
  ]),
 ],
 faq=[
  ("¿Qué es la fotografía macro?", "Es fotografiar a muy corta distancia para que algo pequeño (un insecto, el ojo de una serpiente, el detalle de una joya) se vea grande y con todo su detalle."),
  ("¿Dónde se tomaron estas fotos?", "En Guatemala."),
  ("¿Se alteraron las fotos?", "No se cambia lo que muestran. La culebra bejuquilla se armó uniendo tres tomas de la misma serpiente porque no cabía en una sola."),
 ],
 related=["/fotografia-de-joyeria-y-relojes/", "/articulos/que-es-la-fotografia-de-producto/", "/fotografia-publicitaria/"],
 end=("La misma luz, en lo más pequeño.", "Si tienes un proyecto de naturaleza, macro o producto pequeño, cuéntamelo."),
),
}

# /fotografia-de-joyeria-y-relojes/ is in related above only as a guide path; it is not a guide,
# so the renderer drops it. Keep the inline link in the text instead.
