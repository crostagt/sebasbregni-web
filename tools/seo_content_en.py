"""English pages (/en/...), SEO-KEYWORDS.md section 10, #31 to #37. Same rules as seo_content.py.
Only services that exist in the master .md; prices only the studio packages."""
from seo_content import D

PROD_ES = ("Product photography (ES)", "/fotografia-de-producto/")
JOY_ES = ("Jewelry and watches (ES)", "/fotografia-de-joyeria-y-relojes/")
FOOD_ES = ("Food photography (ES)", "/fotografia-de-comida/")
MODA_ES = ("Fashion and beauty (ES)", "/fotografia-de-moda/")
MOTO_ES = ("Motorcycles (ES)", "/fotografia-de-motos/")
VID_ES = ("Commercial video (ES)", "/video-comercial/")

EN = [
# 31 --------------------------------------------------------------------------
dict(path="/en/", kind="service", lang="en", alt="/", priority="0.9", date=D, rooms=[],
 kicker="Sebas Bregni Photography · Guatemala", serviceType="Commercial photography and film",
 h1="Photographer in Guatemala",
 title="Photographer in Guatemala for brands | Sebas Bregni Photography",
 desc="Commercial photographer and filmmaker in Guatemala: product, jewelry, watches, fashion, food and motorcycles, in studio or on location. From Q900 + VAT.",
 lead="I'm Sebastián Bregni, a photographer and filmmaker in Guatemala. I light products, jewelry, fashion, food and machines for brands and agencies, in my studio or on location, and carry the same light into film.",
 hero="g0a7662", hero_btn="Get a quote",
 aside="Studio product sessions: 5, 10 or 15 photos from Q900 + VAT.",
 sections=[
  dict(id="work", h="What I photograph", toc="What I shoot", blocks=[
   ("p", "Most of my work is for brands that need to sell something: a product on a clean backdrop, a watch in macro, a model wearing a new collection, a plate of food at its best moment. If you are a brand from abroad or an agency producing in Guatemala, this page is the short version in English. The full portfolio lives in <a href=\"/\">The Room</a>, the 3D gallery on the home page."),
   ("list", ["<strong>Product and still life</strong>, lit in the studio for reflections, texture and true colour. <a href=\"/en/product-photography/\">Product photography</a>.",
             "<strong>Jewelry and watches</strong>, close up, where every scratch and every reflection shows.",
             "<strong>Fashion, beauty and accessories</strong> with models in the studio.",
             "<strong>Food and hospitality</strong> on location. <a href=\"/en/food-and-hotel-photography/\">Food and hotel photography</a>.",
             "<strong>Motorcycles</strong> lit like sculpture on a black backdrop.",
             "<strong>Film</strong>: reels and short commercial videos. <a href=\"/en/videographer-guatemala/\">Videographer in Guatemala</a>."]),
   ("pair", "triumph-34", "mg-1381", "A motorcycle in the studio and breakfast on location by Lake Atitlán: the same care for light at two very different scales."),
  ]),
  dict(id="light", h="Light, built for brands", toc="How I work", blocks=[
   ("quote", "Light, built for brands.", "Sebas Bregni Photography"),
   ("p", "Every shoot starts with one question: <strong>where will this photo live?</strong> A vertical ad, an online store, a printed catalogue and a billboard need different crops and different light. I plan the light for the place the image is going, not just for the camera."),
   ("p", "In the studio I have control: five backdrops (white, red, pink, green and light blue), repeatable light and a series that looks consistent from the first frame to the last. On location I bring the light to your restaurant, your terrace or the road."),
   ("cta", "Producing in Guatemala?", "Send me the brief, the formats and your dates. I'll reply with a lighting idea and a number.", "Send my brief"),
  ]),
  dict(id="pricing", h="Clear pricing for studio sessions", toc="Pricing", blocks=[
   ("p", "Product sessions in the studio have fixed prices, paid per final photo, not per hour:"),
   ("prices",),
   ("p", "Campaigns with models, location work and video are quoted per project. A 50% deposit books the date, two rounds of changes are included and files are delivered as high-resolution JPGs through Google Drive."),
  ]),
  dict(id="pages", h="Services in English", toc="Services", blocks=[
   ("p", "Pick the page that matches what you need. Each one explains how I work, what is included and how to book."),
   ("links", ["/en/product-photography/", "/en/food-and-hotel-photography/", "/en/photographer-lake-atitlan/", "/en/videographer-guatemala/"]),
   ("p", "Prefer Spanish? Every service is also explained in the <a href=\"/articulos/\">Spanish articles and guides</a>."),
  ]),
  dict(id="booking", h="How to book", blocks=[
   ("steps", [("Write to me", "Through the <a href=\"/#contact\">quote form</a> or on Instagram: what you sell, how many final photos you need and your dates."),
              ("Get a quote", "With the number of photos, backdrop or location, and whether there are models or video."),
              ("Book with 50%", "The deposit holds your date."),
              ("Shoot and delivery", "I shoot, grade the colour and deliver high-resolution JPGs by Google Drive.")]),
   ("cta", "Ready when you are.", "Tell me the product, the number of photos and the date.", "Start my quote"),
  ]),
 ],
 faq=[
  ("How much does a photographer cost in Guatemala?", "It depends on the job. In my studio, a product session costs Q900 + VAT for 5 photos, Q1,200 + VAT for 10 and Q1,500 + VAT for 15. Campaigns, location work and video are quoted per project."),
  ("Do you work with foreign brands and agencies?", "Yes. I work with brands directly and with agencies, following their art direction or proposing the light from scratch."),
  ("Do you shoot on location or only in the studio?", "Both. Products usually go in the studio; food, hospitality and lifestyle work often happens on location."),
  ("Do you also make videos?", "Yes. I'm a photographer and filmmaker: reels and short commercial films, on their own or alongside a photo session."),
  ("How are the photos delivered?", "High-resolution JPGs with the colour already graded, through Google Drive. RAW files are not included."),
 ],
 related=["/en/product-photography/", "/en/food-and-hotel-photography/", "/en/videographer-guatemala/"],
 cats=[PROD_ES, JOY_ES, FOOD_ES, MODA_ES, MOTO_ES, VID_ES],
 end=("Your next photo starts with the light.", "Tell me what you sell, how many photos you need and when. I'll reply with a clear quote."),
),

# 32 --------------------------------------------------------------------------
dict(path="/en/product-photography/", kind="service", lang="en", alt="/fotografia-de-producto/", priority="0.8", date=D, rooms=[],
 kicker="Service · Product photography", serviceType="Product photography", offers=True,
 h1="Product photographer in Guatemala",
 title="Product photographer in Guatemala, from Q900 | Sebas Bregni",
 desc="Product photography in a studio in Guatemala: five backdrops, colour retouching and fixed prices for 5, 10 or 15 photos (Q900, Q1,200, Q1,500 + VAT).",
 lead="Products lit in the studio so they look like they do in your hand: true colour, controlled reflections and texture you can almost touch. Fixed prices, paid per final photo.",
 hero="mg-1864", hero_btn="Quote my product shoot",
 aside="5 photos Q900 · 10 photos Q1,200 · 15 photos Q1,500. Plus VAT.",
 sections=[
  dict(id="approach", h="A product photo has a job to do", toc="The approach", blocks=[
   ("p", "A product photo is not there to be pretty. It has to make someone stop, understand what they are looking at and want it. On an online store nobody can pick the product up, so the photo does it for them: the size, the material, the real colour."),
   ("p", "That is why I build the light around the object. Glossy plastic, brushed metal, glass and fabric each reflect light differently, and the setup changes with them."),
   ("quote", "If you have to explain the photo, the light didn't do its job."),
  ]),
  dict(id="packages", h="Three packages, one fixed price", toc="Prices", blocks=[
   ("prices",),
   ("p", "The price per photo drops as you order more: Q180 in the 5 photo package, Q120 in the 10 and Q100 in the 15. With 12% VAT the totals are Q1,008, Q1,344 and Q1,680. Changing backdrops costs nothing extra; every final photo counts as one."),
   ("cta", "Not sure which package fits?", "Send me a phone photo of your products and I'll tell you how many shots you need.", "Ask for a recommendation"),
  ]),
  dict(id="backdrops", h="Five backdrops, plenty of looks", toc="Backdrops", blocks=[
   ("p", "The studio has five backdrops: <strong>white, red, pink, green and light blue</strong>. White is the standard for marketplaces and product listings. Colour is for ads, social media and launches, where the product has to stand out in a feed."),
   ("pair", "mg-1965", "g0a3474", "Colour backdrop for a launch and dark, controlled light for a watch in its box."),
   ("p", "Still life is part of the same work: a vase, a few flowers and a pedestal can tell the story of a brand better than a bare product shot."),
   ("img", "mg-6318", "Still life with two vases and lilac flowers on a beige backdrop."),
  ]),
  dict(id="included", h="What's included", blocks=[
   ("list", ["<strong>Product in the studio</strong>, with light built for your product.",
             "<strong>Product with a pet</strong>, if your brand needs it, with basic pet handling included. Few studios offer it.",
             "<strong>Colour retouching</strong> on every delivered photo.",
             "<strong>Delivery through Google Drive</strong> as high-resolution JPGs."]),
   ("img", "g0a8317", "Product with a pet in the studio: a harness and leash on a beige backdrop."),
   ("facts", [("50%", "deposit to book the date"), ("2", "rounds of changes included"), ("Q150", "per extra round, from the third"), ("JPG", "high resolution, no RAW files")]),
  ]),
  dict(id="process", h="How a session works", toc="The process", blocks=[
   ("steps", [("Brief", "What you sell, where the photos will be used and how many you need."),
              ("Quote and booking", "Package, backdrop and date. A 50% deposit holds the date."),
              ("Studio session", "You bring the products and, if it applies, the pet."),
              ("Selection and delivery", "You choose, I grade the colour and deliver by Google Drive.")]),
   ("p", "Jewelry and watches get their own care: macro, reflections and dust under control. Bigger campaigns with models, location or video are quoted per project. The Spanish guide on <a href=\"/fotografia-de-producto/precios/\">product photography prices</a> has more detail."),
   ("cta", "Launching something soon?", "Tell me the product, the number of photos and your date. I'll confirm availability today.", "Book my session"),
  ]),
 ],
 faq=[
  ("How much does product photography cost in Guatemala?", "In my studio, Q900 + VAT for 5 photos, Q1,200 + VAT for 10 and Q1,500 + VAT for 15, with colour retouching and delivery through Google Drive."),
  ("Do you charge per hour?", "No. I charge per final delivered photo, so you know the total before the session."),
  ("Can I get photos on a white background for Amazon or my online store?", "Yes. White is one of the five backdrops, along with red, pink, green and light blue."),
  ("Do you deliver RAW files?", "No. You get high-resolution JPGs with the colour already graded."),
  ("Can I ask for changes?", "Yes. Two rounds of changes are included; from the third, each round is Q150."),
 ],
 related=["/en/", "/en/videographer-guatemala/", "/fotografia-de-producto/precios/"],
 cats=[PROD_ES, JOY_ES, ("Product with pets (ES)", "/fotografia-de-producto/con-mascotas/")],
 end=("Your product, the way it really is.", "Pick 5, 10 or 15 photos. I'll confirm the date and backdrop in one message."),
),

# 34 --------------------------------------------------------------------------
dict(path="/en/food-and-hotel-photography/", kind="service", lang="en", alt="/fotografia-de-comida/", priority="0.8", date=D, rooms=[],
 kicker="Service · Food and hospitality", serviceType="Food and hospitality photography",
 h1="Food and hotel photography in Guatemala",
 title="Food and hotel photographer in Guatemala | Sebas Bregni",
 desc="Food and hospitality photography on location in Guatemala: plates, drinks, cooks, gardens and terraces for restaurants and hotels. Quoted per project.",
 lead="Food photographed where it is made and served: in the kitchen, by the pool, on a terrace in front of the lake. For restaurants and hotels that want guests to feel the place before they arrive.",
 hero="mg-1584", hero_btn="Quote my food shoot",
 aside="Restaurants and hotels: on location, quoted per project.",
 sections=[
  dict(id="where", h="Shot where it happens", toc="On location", blocks=[
   ("p", "A plate tastes different depending on where you eat it. That is why most of my food and hospitality work happens on location: I bring the light to your kitchen, your dining room or your garden, and the photo keeps the place in it."),
   ("pair", "mg-1381", "mg-0786", "Breakfast on a terrace facing Lake Atitlán, and a salad served in the garden."),
   ("p", "For a hotel this matters even more. A guest booking from abroad is not only choosing a room; they are choosing a breakfast, a view and the people who will look after them."),
   ("quote", "Guests book the experience. The photo is the first taste of it."),
  ]),
  dict(id="what", h="What I photograph", blocks=[
   ("list", ["<strong>Dishes and menus</strong>: plated, overhead or close up, with the light that makes the texture read.",
             "<strong>Drinks</strong>: a glass of wine by the pool, a cocktail at the bar.",
             "<strong>The kitchen and the people</strong>: cooks, hands working dough, service in motion.",
             "<strong>Origin</strong>: the garden, the harvest, the ingredients before they reach the plate.",
             "<strong>Guest moments</strong>: breakfast on the terrace, lunch by the water."]),
   ("img", "mg-1788", "A cook with a basket of freshly harvested vegetables in the garden."),
   ("cta", "Opening a new menu or season?", "Tell me the place, the dishes and the dates. I'll plan the shoot around your service.", "Plan my shoot"),
  ]),
  dict(id="dough", h="From the dough to the table", toc="Process shots", blocks=[
   ("p", "Process shots sell as much as the finished dish. Hands stretching dough, flour in the air, a pizza coming out of the wood-fired oven: they tell people the food is made by someone, here, today."),
   ("pair", "g0a7955", "g0a8002", "Dough stretched by hand and the finished pizza, shot overhead."),
   ("p", "The finished plate still gets its hero shot. Overhead for pizza and sharing plates, a lower angle for burgers, desserts and anything with height."),
  ]),
  dict(id="uses", h="Where the photos go", toc="Uses", blocks=[
   ("p", "Before the shoot I ask where the photos will live: the website, booking platforms, delivery apps, printed menus or social media. Each one needs its own crop, and a vertical frame for stories is not the same as a wide frame for a website header."),
   ("facts", [("On location", "kitchen, dining room, garden or terrace"), ("JPG", "high resolution, colour graded"), ("Drive", "delivery through Google Drive")]),
  ]),
  dict(id="booking", h="How we work", toc="Booking", blocks=[
   ("steps", [("Brief", "The place, the dishes or spaces you want to show and where the photos will be used."),
              ("Quote", "Food and hospitality work is quoted per project: number of final photos, location and time on site."),
              ("Shoot day", "Planned around your service so the kitchen keeps working."),
              ("Delivery", "Colour-graded JPGs through Google Drive.")]),
   ("p", "Extra crew changes the budget and is quoted per project. More examples in Spanish in <a href=\"/fotografia-para-restaurantes/\">photography for restaurants</a>."),
   ("cta", "Want your place to look as good as it tastes?", "Send me your menu or a few phone photos of the space. I'll reply with an idea and a quote.", "Get a quote"),
  ]),
 ],
 faq=[
  ("How much does food photography cost in Guatemala?", "Food and hospitality shoots are quoted per project, depending on the number of final photos, the location and the time on site. Send me your list and I'll give you a number."),
  ("Do you photograph at the restaurant or hotel?", "Yes. Most food and hospitality work happens on location, in your kitchen, dining room, garden or terrace."),
  ("How long does a restaurant shoot take?", "It depends on the number of dishes. I plan the shoot around your service so the kitchen keeps working."),
  ("Can I use the photos on delivery apps and booking sites?", "Yes. Tell me where they will be used and I'll shoot the crops each platform needs."),
 ],
 related=["/en/photographer-lake-atitlan/", "/fotografia-para-restaurantes/", "/en/"],
 cats=[FOOD_ES, ("Restaurants (ES)", "/fotografia-para-restaurantes/")],
 end=("Let people taste it with their eyes.", "Tell me the place, the dishes and the date. I'll reply with a plan and a quote."),
),

# 35 --------------------------------------------------------------------------
dict(path="/en/photographer-lake-atitlan/", kind="service", lang="en", priority="0.7", date=D, rooms=[],
 kicker="On location · Lake Atitlán", serviceType="Commercial photography on location",
 h1="Photographer at Lake Atitlán",
 title="Photographer at Lake Atitlán, Guatemala | Sebas Bregni",
 desc="Commercial photography and film at Lake Atitlán, Guatemala: food, hospitality and landscape for hotels, restaurants and brands. On location, quoted per project.",
 lead="The lake, the volcanoes and the morning light do half the work. My job is the other half: making the food, the place and the people read as clearly as the view behind them.",
 hero="mg-1381", hero_btn="Quote a shoot at the lake",
 aside="Food, hospitality and film at the lake. Quoted per project.",
 sections=[
  dict(id="lake", h="Working with the lake", toc="The light at the lake", blocks=[
   ("p", "Lake Atitlán is one of the most photographed places in Guatemala, which is exactly the problem: every photo of the view looks like every other photo of the view. For a hotel or a restaurant, the view is the backdrop, not the subject. The subject is what you serve and how it feels to be there."),
   ("p", "The light changes fast over the water. Mornings are clear and soft; by midday the sun is hard and the lake turns into a mirror. I plan the shots around those hours."),
   ("p", "That planning also covers the practical side: the kitchen's schedule, when the terrace is free of guests, where the sun falls on each table. A good location day is mostly decided before the camera comes out of the bag."),
   ("quote", "The view is the backdrop. The subject is what you serve."),
  ]),
  dict(id="project", h="The Lake Atitlán project", toc="The project", blocks=[
   ("p", "One of the rooms in my portfolio is <strong>Lake Atitlán</strong>: food and hospitality photographed by the water. Breakfast on a terrace facing the volcano, lunch by the pool, the garden where the vegetables come from and the people who cook them."),
   ("pair", "mg-1788", "mg-1736", "From the garden: a cook with the harvest, and hands pulling radishes."),
   ("img", "mg-1584", "A chicken and vegetable plate with a glass of white wine by the pool."),
   ("cta", "Hotel or restaurant by the lake?", "Tell me what you want to show and when. I'll plan the shoot around the best light.", "Plan a lake shoot"),
  ]),
  dict(id="film", h="Film at the lake", toc="Film", blocks=[
   ("p", "Some places need movement: water, wind in the trees, a boat crossing. <em>Jungle and ruins</em> is one of my films, with jungle, lake and Maya ruins."),
   ("video", "film-jungle", "Jungle and ruins: jungle, lake and Maya ruins."),
   ("p", "Video can be shot on the same trip as the photos. More about my film work on the <a href=\"/en/videographer-guatemala/\">videographer page</a>."),
  ]),
  dict(id="what", h="What I can shoot there", toc="What I shoot", blocks=[
   ("list", ["<strong>Food and drinks</strong> for restaurants and hotels, plated and in context.",
             "<strong>Hospitality moments</strong>: breakfast, service, the garden, the pool.",
             "<strong>Products in the landscape</strong> for brands that want the lake behind them.",
             "<strong>Short films and reels</strong> on the same trip."]),
  ]),
  dict(id="booking", h="Planning a shoot", toc="Booking", blocks=[
   ("steps", [("Brief", "The place, what you want to show and where the photos will be used."),
              ("Quote", "Location work is quoted per project, including travel and setup."),
              ("Shoot", "Timed for the light: early mornings for the soft hours over the water."),
              ("Delivery", "Colour-graded high-resolution JPGs through Google Drive.")]),
   ("cta", "Let's catch the morning light.", "Send me your dates and what you need.", "Get a quote"),
  ]),
 ],
 faq=[
  ("Do you shoot at Lake Atitlán?", "Yes. I've photographed food and hospitality by the lake and shot film there. Location work is quoted per project."),
  ("What is the best time of day to photograph Lake Atitlán?", "Early morning. The light is soft and the water is calmer; by midday the sun is hard and the lake reflects it."),
  ("Do you photograph hotels and restaurants by the lake?", "Yes: food, drinks, service, gardens and terraces. Tell me what you want to show and I'll plan it."),
  ("Can you shoot video on the same trip?", "Yes. Photos and film can be planned together and quoted as one project."),
 ],
 related=["/en/food-and-hotel-photography/", "/en/videographer-guatemala/", "/en/"],
 cats=[FOOD_ES, VID_ES],
 end=("The lake is waiting.", "Tell me the place and your dates. I'll reply with a plan and a quote."),
),

# 37 --------------------------------------------------------------------------
dict(path="/en/videographer-guatemala/", kind="service", lang="en", alt="/video-comercial/", priority="0.8", date=D, rooms=[],
 kicker="Service · Film", serviceType="Commercial video production",
 h1="Videographer in Guatemala",
 title="Videographer and filmmaker in Guatemala | Sebas Bregni",
 desc="Commercial videographer and filmmaker in Guatemala: reels, product films, fashion and motorcycles, lit like my photographs. Quoted per project.",
 lead="I'm a photographer and filmmaker. The light I build for a still photo carries into film: reels for social media, short product films, fashion and machines in motion.",
 hero="triumph-front", hero_btn="Quote my video",
 aside="Reels and commercial films. Quoted per project.",
 sections=[
  dict(id="light", h="Film with a photographer's light", toc="The approach", blocks=[
   ("p", "Most video looks flat because it is lit like video: one bright light, everything visible, nothing to look at. I light film the way I light a photograph, so every frame could be a still. Reflections are controlled, shadows have shape, the product stays the hero."),
   ("quote", "Every frame should hold up as a photograph."),
   ("p", "That makes a difference on vertical formats, where a reel has one or two seconds to stop someone scrolling."),
   ("p", "It also means the photos and the film of a campaign look like they belong together. Same light, same colour, same brand. When a launch needs both, I plan them as one production instead of two crews with two different looks."),
  ]),
  dict(id="product", h="Product and watches", toc="Product films", blocks=[
   ("p", "A watch is a small, reflective object that hates bad light. This vertical film is part of the Citizen project in my portfolio: macro, slow movement and highlights running across the dial."),
   ("video", "film-citizen", "Citizen watch film, vertical, from the portfolio."),
   ("p", "The same goes for bags, bottles or devices: the camera moves slowly, the light reveals the material. The Spanish page on <a href=\"/video-de-producto/\">product video</a> goes deeper."),
   ("cta", "Have a product that needs to move?", "Tell me what it is and where the video will run. I'll reply with an idea and a quote.", "Pitch me your product"),
  ]),
  dict(id="fashion", h="Fashion and accessories", toc="Fashion films", blocks=[
   ("p", "Fashion film is about fabric and attitude: how a dress moves, how a bag hangs from a hand. Shot vertical for reels and stories."),
   ("video", "film-editorial", "Fashion editorial film, vertical."),
   ("video", "film-handbags-1", "Handbags film, vertical."),
  ]),
  dict(id="machines", h="Machines and places", toc="Motorcycles and places", blocks=[
   ("p", "A motorcycle in the studio, lit like sculpture, and wider films where the place is the story. The Triumph Speed Twin 1200 film is part of my portfolio; it is a project, shot in the studio."),
   ("video", "film-triumph", "Triumph Speed Twin 1200 film, vertical."),
   ("video", "film-environment", "Environment film, horizontal."),
  ]),
  dict(id="booking", h="How a video project works", toc="Booking", blocks=[
   ("steps", [("Brief", "What you want to show, where the video will run (reels, website, ads) and the formats."),
              ("Quote", "Video is quoted per project: shoot days, location, models and editing."),
              ("Shoot", "In the studio or on location, often on the same day as the photos."),
              ("Edit and delivery", "Edited in the formats you need, delivered through Google Drive.")]),
   ("p", "Photos and video can be shot together, which saves a second production day. See also <a href=\"/video-para-redes-sociales/\">video for social media</a> (in Spanish)."),
   ("cta", "Photos and video, one production.", "Send me the brief and the formats.", "Get a video quote"),
  ]),
 ],
 faq=[
  ("How much does a commercial video cost in Guatemala?", "Video is quoted per project, depending on shoot days, location, models and editing. Send me the brief and I'll give you a number."),
  ("Do you make reels for Instagram and TikTok?", "Yes. I shoot vertical films for reels and stories, lit like my photographs."),
  ("Can you shoot photos and video on the same day?", "Yes. Planning both together saves a second production day."),
  ("Do you edit the videos too?", "Yes. I deliver the edited film in the formats you need."),
  ("Do you work on location?", "Yes, in the studio or on location in Guatemala."),
 ],
 related=["/en/product-photography/", "/en/photographer-lake-atitlan/", "/en/"],
 cats=[VID_ES, MOTO_ES, MODA_ES],
 end=("Let's make it move.", "Tell me what you want to film and where it will run. I'll reply with an idea and a quote."),
),
]
