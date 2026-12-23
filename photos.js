/* ============================================================
   CHIRAG ANAND — PORTRAIT OF WORK
   Add new work here: drop the image into assets/, then add one
   line to `photos`. Pick a sector from `sectors`. Nothing else.
   ============================================================ */

window.PORTFOLIO = {

  sectors: [
    { id: "eat",      name: "Food & beverage",    desc: "Menus, signature serves and plating — styled and shot in natural light." },
    { id: "space",    name: "Venue spaces",       desc: "Interiors, terraces and corners — calm, listing-ready frames of rooms and venues." },
    { id: "people",   name: "Vibes",              desc: "Chefs, teams and guests — unposed moments in the kitchen and around the table." },
    { id: "live",     name: "Events",             desc: "Stage, sound and dancefloor — live coverage and DJ nights shot in low light." },
    { id: "detail",   name: "Details & products", desc: "Still-life and product frames with a soft hand — styled for packaging and brand stories." },
    { id: "wellness", name: "Wellness & movement",desc: "Stillness, breath and slow practice — a full session in natural light, plus a short vertical film." }
  ],

  photos: [
    /* ---------- LIVE EVENTS ---------- */
    { file: "live-02.jpg", ratio: 1.777, sector: "live", title: "Live percussion", alt: "Two percussionists playing a live set on a warm-lit stage" },
    { file: "live-05.jpg", ratio: 1.777, sector: "live", title: "Dancefloor", alt: "Couple dancing in a crowd under pink stage light" },
    { file: "live-01.jpg", ratio: 0.667, sector: "live", title: "Live vocal", alt: "Singer performing under stage lights" },
    { file: "live-03.jpg", ratio: 0.563, sector: "live", title: "Late set", alt: "DJ at the decks in black and white, backlit by stage haze" },
    { file: "live-04.jpg", ratio: 0.562, sector: "live", title: "Hands on the drum", alt: "Percussionist playing under coloured stage lights" },

    /* ---------- FOOD & DRINK ---------- */
    { file: "eat-01.jpg", ratio: 0.667, sector: "eat", title: "Chocolate cake", alt: "Dark chocolate cake with cocoa dusting on a plate" },
    { file: "eat-02.jpg", ratio: 0.8,   sector: "eat", title: "Latte art", alt: "Milk being poured into a cup to make latte art" },
    { file: "eat-03.jpg", ratio: 1.25,  sector: "eat", title: "Matcha latte", alt: "Matcha latte seen from above" },
    { file: "eat-04.jpg", ratio: 0.8,   sector: "eat", title: "Iced coffee", alt: "Two iced drinks on a table with a hand reaching in" },
    { file: "eat-05.jpg", ratio: 0.8,   sector: "eat", title: "Flatbreads", alt: "Flatbreads carried on wooden boards" },
    { file: "eat-06.jpg", ratio: 0.8,   sector: "eat", title: "Hummus bowl", alt: "Hummus bowl topped with pickled onion and herbs" },
    { file: "eat-07.jpg", ratio: 0.8,   sector: "eat", title: "Twice-baked puffs", alt: "Golden twice-baked puffs served with a dip" },
    { file: "eat-08.jpg", ratio: 0.667, sector: "eat", title: "Affogato", alt: "Affogato in a metal cup by a sunny window" },
    { file: "eat-09.jpg", ratio: 0.631, sector: "eat", title: "Wood-fired slice", alt: "Wood-fired flatbread topped with cured meat and cheese" },

    /* ---------- VENUES & SPACES ---------- */
    { file: "space-01.jpg", ratio: 0.8,   sector: "space", title: "Corner table", alt: "Guest reading at a window table in a plant-filled cafe" },
    { file: "space-02.jpg", ratio: 0.667, sector: "space", title: "Balcony seating", alt: "Open-air balcony seating with plants and terracotta walls" },
    { file: "space-03.jpg", ratio: 0.667, sector: "space", title: "Table for two", alt: "Guests at a table beside a leafy balcony" },
    { file: "space-04.jpg", ratio: 0.8,   sector: "space", title: "Lunch service", alt: "Woman having lunch at a bright window table" },

    /* ---------- PEOPLE & CRAFT ---------- */
    { file: "people-01.jpg", ratio: 0.667, sector: "people", title: "Reading the menu", alt: "Two guests reading a menu together" },
    { file: "people-02.jpg", ratio: 0.667, sector: "people", title: "New friend", alt: "Child holding a puppy at a table" },
    { file: "people-03.jpg", ratio: 0.667, sector: "people", title: "Service line", alt: "Kitchen team working at the service line" },
    { file: "people-04.jpg", ratio: 0.8,   sector: "people", title: "Plating", alt: "Chef in whites plating a dish" },
    { file: "people-05.jpg", ratio: 0.667, sector: "people", title: "Clay pot", alt: "Chef holding a clay pot in a plant-filled dining room" },
    { file: "people-06.jpg", ratio: 0.8,   sector: "people", title: "Steam and pastry", alt: "Two chefs with a bamboo steamer" },
    { file: "people-07.jpg", ratio: 0.8,   sector: "people", title: "Slow afternoon", alt: "Woman at a window table with a drink, looking out" },

    /* ---------- DETAILS & PRODUCTS ---------- */
    { file: "detail-01.jpg", ratio: 0.8,   sector: "detail", title: "Gift hamper", alt: "Hands holding an open gift hamper of snacks" },
    { file: "detail-02.jpg", ratio: 0.667, sector: "detail", title: "In hand", alt: "Hands holding a pink flower in a dark kitchen" },

    /* ---------- WELLNESS & MOVEMENT ---------- */
    { file: "wellness-01.jpg", ratio: 0.666, sector: "wellness", title: "Low lunge", alt: "Yoga practice — low lunge on a mat" },
    { file: "wellness-02.jpg", ratio: 0.666, sector: "wellness", title: "Standing stretch", alt: "Yoga practice — standing side stretch under a canopy" },
    { file: "wellness-03.jpg", ratio: 1.779, sector: "wellness", title: "Seated fold", alt: "Yoga practice — deep seated fold in a bright courtyard" },
    { file: "wellness-04.jpg", ratio: 0.8,   sector: "wellness", title: "Hands on the mat", alt: "Hands resting on a yoga mat, close detail" },
    { file: "wellness-05.jpg", ratio: 1.5,   sector: "wellness", title: "Side reach", alt: "Yoga practice — wide-legged side reach beside a wood wall" },
    { file: "wellness-06.jpg", ratio: 0.8,   sector: "wellness", title: "Quiet fold", alt: "Yoga practice — seated forward fold against a dark wood wall" },
    { file: "wellness-07.jpg", ratio: 1.5,   sector: "wellness", title: "Arms open", alt: "Yoga practice — standing with arms raised and face lifted" },
    { file: "wellness-08.jpg", ratio: 1.778, sector: "wellness", title: "Inversion", alt: "Yoga practice — shoulder stand in black and white" },
    { file: "wellness-09.jpg", ratio: 0.8,   sector: "wellness", title: "Seated twist", alt: "Yoga practice — seated spinal twist on a rug" },
    { file: "wellness-10.jpg", ratio: 0.667, sector: "wellness", title: "Legs up", alt: "Yoga practice — legs raised straight above the mat" },
    { file: "wellness-11.jpg", ratio: 1.778, sector: "wellness", title: "Forward fold", alt: "Yoga practice — standing forward fold in a bright courtyard" },
    { file: "wellness-12.jpg", ratio: 0.8,   sector: "wellness", title: "Side seat", alt: "Yoga practice — seated side stretch beneath a wall relief" }
  ],

  /* group: "live" | "food" | "music" */
  links: [
    /* ---------- LIVE EVENTS & STAGE ---------- */
    { group: "live", title: "Festival closing set", meta: "", url: "https://www.instagram.com/haustheview/p/DG2xBWjtC2G/" },
    { group: "live", title: "Festival room footage", meta: "", url: "https://www.instagram.com/haustheview/p/DG0qvxWS_44/" },
    { group: "live", title: "Live wedding reel", meta: "", url: "https://www.instagram.com/reel/DVJq6x2Ex3S/" },
    { group: "live", title: "Live percussion at a festival", meta: "", url: "https://www.instagram.com/haustheview/p/DgXi0ZoCDfT/" },
    { group: "live", title: "Party reel · night one", meta: "", url: "https://www.instagram.com/haustheview/p/Da8TKjziEbr/" },
    { group: "live", title: "Party reel · night two", meta: "", url: "https://www.instagram.com/haustheview/p/Da8R-ahCIah/" },
    { group: "live", title: "Cookout reel · first cut", meta: "", url: "https://www.instagram.com/sage.spins/p/DcDxKt5DDMx/" },
    { group: "live", title: "Cookout reel · recap", meta: "", url: "https://www.instagram.com/savepuri__/p/DcJe9rFk4Z7/" },

    /* ---------- FOOD, DRINK & VENUES ---------- */
    { group: "food", title: "Cocktail reel", meta: "Dec 2026", url: "https://www.instagram.com/cafelento.in/p/Dg4BiroiAYW/" },
    { group: "food", title: "Chocolate cake reel", meta: "Dec 2026", url: "https://www.instagram.com/cafelento.in/p/Dg7NTbjCBcM/" },
    { group: "food", title: "Coffee ritual reel", meta: "Dec 2026", url: "https://www.instagram.com/cafelento.in/p/DgeweNHCOix/" },
    { group: "food", title: "Morning café reel", meta: "Nov 2026", url: "https://www.instagram.com/cafelento.in/reel/Dfi8blhxij_/" },
    { group: "food", title: "Dessert reel", meta: "Nov 2026", url: "https://www.instagram.com/cafelento.in/reel/DfWrtbUz-wX/" },
    { group: "food", title: "Café moments", meta: "Nov 2026", url: "https://www.instagram.com/cafelento.in/p/DfOZMf7CBQH/" },
    { group: "food", title: "Gift box reel", meta: "Oct 2026", url: "https://www.instagram.com/cafelento.in/reel/DfKKuIcznrD/" },
    { group: "food", title: "Gift box feature", meta: "Oct 2026", url: "https://www.instagram.com/cafelento.in/p/De6bynCuE42/" },
    { group: "food", title: "Coffee pour reel", meta: "Sep 2026", url: "https://www.instagram.com/cafelento.in/reel/DdoRQtgTvRl/" },
    { group: "food", title: "Dining by day reel", meta: "Oct 2026", url: "https://www.instagram.com/tsuki_pune/reel/DfG1bDfAlDi/" },
    { group: "food", title: "Menu highlights", meta: "Oct 2026", url: "https://www.instagram.com/tsuki_pune/p/DfCo93fCI6D/" },
    { group: "food", title: "Sushi night", meta: "Oct 2026", url: "https://www.instagram.com/tsuki_pune/p/DePIq3RiGVq/" },
    { group: "food", title: "Day to night reel", meta: "Oct 2026", url: "https://www.instagram.com/tsuki_pune/reel/DeMXSdFo2c1/" },
    { group: "food", title: "Signature cocktail", meta: "Sep 2026", url: "https://www.instagram.com/tsuki_pune/p/Dd6KT0kCHtp/" },
    { group: "food", title: "Guest favourites", meta: "Sep 2026", url: "https://www.instagram.com/tsuki_pune/p/DdbgSc9iF_e/" },
    { group: "food", title: "Mocktail menu · one", meta: "Aug 2026", url: "https://www.instagram.com/tsuki_pune/p/DcNh-XADyiW/" },
    { group: "food", title: "Mocktail menu · two", meta: "Aug 2026", url: "https://www.instagram.com/tsuki_pune/p/DcL9YdD9ho/" },
    { group: "food", title: "Menu glossary · one", meta: "Jun 2026", url: "https://www.instagram.com/tsuki_pune/p/DZhh8FRj8d9/" },
    { group: "food", title: "Menu glossary · two", meta: "May 2026", url: "https://www.instagram.com/tsuki_pune/p/DYJ8E54iNCM/" },
    { group: "food", title: "Ice craft reel", meta: "Oct 2026", url: "https://www.instagram.com/icex.india/reel/DerQnCoMJrk/" },
    { group: "food", title: "Water to diamond reel", meta: "Sep 2026", url: "https://www.instagram.com/icex.india/reel/Ddvc6WyMsYS/" },
    { group: "food", title: "Food shoot reel", meta: "", url: "https://www.instagram.com/yana_nath/reel/DeeN--RBZKp/" },
    { group: "food", title: "Salon reel", meta: "Dec 2026", url: "https://www.instagram.com/waxonwaxoff.in/reel/DgugrKYoBCJ/" },
    { group: "food", title: "Bakery shoot", meta: "Oct 2026", url: "https://www.instagram.com/yana_nath/p/Dd8dgOJDKsA/" },

    /* ---------- MUSIC & MIXES ---------- */
    { group: "music", title: "Progressive set", meta: "YouTube", url: "https://youtu.be/F3qW_3f3S7E" }
  ]
};
