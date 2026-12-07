from models import db, HolidayIdeas,Location,HolidayDetails

def load_location():
    location=[
    # Aso Rock
    {
        "holiday_id": 2,
        "about": "Aso Rock is a 400-metre granite monolith that rises above Abuja, Nigeria's capital. The city was planned around it, and the Presidential Villa, the National Assembly and the Supreme Court sit at its foot in the Three Arms Zone.",
        "time_to_travel": "November to February (dry season)",
        "stay": "Hotels and guest lodges in Asokoro and Maitama, a short drive from the rock",
        "direction": "Fly into Nnamdi Azikiwe International Airport, about 40 minutes by road",
        "price": 120,
        "todo": [
            "Photograph the rock from Millennium Park, Abuja's largest park",
            "Take a boat ride and watch the sunset at Jabi Lake",
            "Visit the National Mosque and the National Christian Centre",
            "Shop for crafts at the Abuja Arts and Crafts Village",
        ],
    },
    # Obudu Mountain Resort
    {
        "holiday_id": 3,
        "about": "Once known as the Obudu Cattle Ranch, this resort sits about 1,500 metres up on the Obudu Plateau. It is famous for its cool climate, rolling green hills and one of the longest cable car rides in Africa.",
        "time_to_travel": "November to March",
        "stay": "Chalets, lodges and suites inside the resort",
        "direction": "Fly to Calabar, then about 5 to 6 hours by road",
        "price": 140,
        "todo": [
            "Ride the cable car from the foot of the plateau to the top",
            "Walk the canopy walkway through the forest",
            "Swim in the natural pool near the waterfall",
            "Hike or take a guided nature trail across the ranch",
        ],
    },
    # Transcorp Hilton Abuja
    {
        "holiday_id": 4,
        "about": "One of the best-known hotels in West Africa, the Transcorp Hilton opened in 1987 and stands in the leafy Maitama district with views of Aso Rock. It has hundreds of rooms, large gardens and a big outdoor pool.",
        "time_to_travel": "November to February",
        "stay": "Rooms and suites in the hotel itself",
        "direction": "About 40 minutes by road from Abuja airport",
        "price": 220,
        "todo": [
            "Relax by the outdoor pool and in the gardens",
            "Dine at the hotel's Nigerian and international restaurants",
            "Visit nearby Aso Rock and Millennium Park",
            "Shop at the hotel's arcade and nearby Wuse Market",
        ],
    },
    # Yankari National Park
    {
        "holiday_id": 5,
        "about": "Yankari is Nigeria's best-known wildlife park, home to elephants, baboons, antelope and hundreds of bird species. Its crystal-clear Wikki Warm Springs stay at about 31°C all year.",
        "time_to_travel": "December to April, when animals gather near water",
        "stay": "Wikki Camp lodges and chalets inside the park",
        "direction": "About 2 hours by road from Bauchi city",
        "price": 60,
        "todo": [
            "Go on an early-morning game drive",
            "Swim in the Wikki Warm Springs",
            "Explore the Marshall Caves and ancient rock paintings",
            "Visit the old iron-smelting sites at Dukke Wells",
        ],
    },
    # Eko Hotels and Suites
    {
        "holiday_id": 6,
        "about": "Eko Hotels and Suites is a large hotel complex on Victoria Island, close to the beach and Eko Atlantic City. It hosts many of Lagos's biggest concerts, conferences and weddings.",
        "time_to_travel": "November to March",
        "stay": "Rooms and suites across the hotel's four buildings",
        "direction": "About 45 minutes by road from Murtala Muhammed Airport",
        "price": 200,
        "todo": [
            "Relax by the pools and in the hotel gardens",
            "Visit Eko Atlantic and Bar Beach",
            "Shop for art at Nike Art Gallery in Lekki",
            "Enjoy Lagos nightlife on Victoria Island",
        ],
    },
    # Lekki Conservation Centre
    {
        "holiday_id": 7,
        "about": "A protected wetland and forest in the middle of Lagos, the Lekki Conservation Centre has one of the longest canopy walkways in Africa, about 400 metres long. Monkeys, monitor lizards and colourful birds live here.",
        "time_to_travel": "November to March",
        "stay": "Hotels and apartments in Lekki, a few minutes away",
        "direction": "About 1 hour by road from Lagos airport",
        "price": 150,
        "todo": [
            "Cross the canopy walkway high above the forest",
            "Spot monkeys and birds along the boardwalks",
            "Have a picnic in the family park",
            "Visit nearby Lekki beaches and art markets",
        ],
    },
    # Olumo Rock
    {
        "holiday_id": 8,
        "about": "Olumo Rock sheltered the Egba people during 19th-century wars and is the reason Abeokuta was founded. Today steps and a lift take visitors to the top for wide views over the city.",
        "time_to_travel": "November to March",
        "stay": "Hotels and guest houses in Abeokuta",
        "direction": "About 2 hours by road from Lagos",
        "price": 50,
        "todo": [
            "Climb to the top for views over Abeokuta",
            "See the shrines and old hiding places on the rock",
            "Buy hand-dyed adire cloth at Itoku Market",
            "Visit the Centenary Hall and the Ake Palace",
        ],
    },
    # Zuma Rock
    {
        "holiday_id": 9,
        "about": "Zuma Rock is a huge monolith about 725 metres high, often called the Gateway to Abuja. Some people see a human face on its side, and it appears on the 100 naira note.",
        "time_to_travel": "November to February",
        "stay": "Hotels in Suleja, Madalla or northern Abuja",
        "direction": "About 45 minutes by road from central Abuja",
        "price": 70,
        "todo": [
            "Stop for photos at the viewpoint on the Abuja–Kaduna road",
            "Take a guided walk around the base of the rock",
            "Visit nearby Suleja and its pottery workshops",
            "Combine the trip with a day in Abuja",
        ],
    },
    # Stone Town
    {
        "holiday_id": 10,
        "about": "Stone Town is the old heart of Zanzibar City and a UNESCO World Heritage Site. Its narrow streets mix Swahili, Arab, Indian and European buildings, famous carved wooden doors and busy markets.",
        "time_to_travel": "June to October and December to February",
        "stay": "Boutique hotels in restored merchant houses",
        "direction": "Fly into Abeid Amani Karume International Airport, 15 minutes away",
        "price": 90,
        "todo": [
            "Eat street food at the Forodhani Gardens night market",
            "Take a spice farm tour",
            "Visit the Old Fort and the Freddie Mercury House",
            "Watch the sunset on a traditional dhow cruise",
        ],
    },
    # Nungwi Beach
    {
        "holiday_id": 11,
        "about": "Nungwi sits at the northern tip of Zanzibar, with white sand and turquoise water. It is a fishing village famous for building traditional wooden dhows and for some of the island's best sunsets.",
        "time_to_travel": "June to October",
        "stay": "Beach resorts and bungalows along the shore",
        "direction": "About 1 hour by road from Zanzibar airport",
        "price": 110,
        "todo": [
            "Swim and relax on the white-sand beach",
            "See sea turtles at the Mnarani Turtle Conservation Pond",
            "Go snorkelling or diving near Mnemba Island",
            "Watch dhows being built by hand",
        ],
    },
    # Kendwa Beach
    {
        "holiday_id": 12,
        "about": "Kendwa is a calm beach just south of Nungwi. Because the tide changes less here, you can swim at almost any time of day, and it is known for its monthly full-moon beach parties.",
        "time_to_travel": "June to October",
        "stay": "Beach resorts and guest houses",
        "direction": "About 1 hour by road from Zanzibar airport",
        "price": 100,
        "todo": [
            "Swim at any tide in the calm water",
            "Join a full-moon beach party",
            "Take a sunset dhow cruise",
            "Snorkel on the nearby reefs",
        ],
    },
    # Mnemba Island
    {
        "holiday_id": 13,
        "about": "Mnemba is a small private island surrounded by a protected marine area. Its coral reefs are some of the best in East Africa for snorkelling and diving, and dolphins are often seen nearby.",
        "time_to_travel": "June to October",
        "stay": "A small number of luxury beach villas",
        "direction": "Drive to the north-east coast, then a short boat ride",
        "price": 1100,
        "todo": [
            "Snorkel or dive on the coral reefs",
            "Swim with dolphins on a guided trip",
            "Watch green turtles nest on the beach",
            "Relax in a barefoot beach villa",
        ],
    },
    # Prison Island
    {
        "holiday_id": 14,
        "about": "Changuu, better known as Prison Island, is a short boat ride from Stone Town. A prison was built here in the 1890s but used as a quarantine station instead. Today it is home to giant Aldabra tortoises.",
        "time_to_travel": "All year, best from June to October",
        "stay": "Hotels in Stone Town, a 30-minute boat ride away",
        "direction": "30-minute boat ride from Stone Town",
        "price": 70,
        "todo": [
            "Meet and feed the giant tortoises",
            "Explore the old prison buildings",
            "Snorkel off the island's beach",
            "Combine the trip with a sandbank picnic",
        ],
    },
    # Jozani Forest
    {
        "holiday_id": 15,
        "about": "Jozani Chwaka Bay is Zanzibar's only national park. It protects the rare Zanzibar red colobus monkey, which lives nowhere else in the world, as well as mangrove forests.",
        "time_to_travel": "June to October",
        "stay": "Beach hotels in Paje or Jambiani, 20 minutes away",
        "direction": "About 45 minutes by road from Stone Town",
        "price": 60,
        "todo": [
            "See red colobus monkeys up close",
            "Walk the boardwalk through the mangroves",
            "Take a guided forest trail",
            "Visit nearby Paje and Jambiani beaches",
        ],
    },
    # Nosy Be
    {
        "holiday_id": 16,
        "about": "Nosy Be is Madagascar's best-known holiday island, with warm sea, beaches and the sweet smell of ylang-ylang plantations. Lemurs live in the Lokobe forest, and whale sharks visit from October to December.",
        "time_to_travel": "April to December",
        "stay": "Beach resorts and bungalows around the island",
        "direction": "Fly into Fascene Airport on the island",
        "price": 95,
        "todo": [
            "Watch the sunset from Mount Passot",
            "Spot lemurs in Lokobe National Park",
            "Swim with whale sharks (October to December)",
            "Take a boat trip to Nosy Komba and Nosy Tanikely",
        ],
    },
    # Avenue of the Baobabs
    {
        "holiday_id": 17,
        "about": "A dirt road lined with giant Grandidier's baobab trees, some of them hundreds of years old. It is one of the most photographed places in Madagascar, especially at sunrise and sunset.",
        "time_to_travel": "April to November",
        "stay": "Beach hotels and bungalows in Morondava",
        "direction": "Fly to Morondava, then 30 minutes by road",
        "price": 60,
        "todo": [
            "Photograph the baobabs at sunset",
            "See the 'Baobabs Amoureux', two trees twisted together",
            "Visit Kirindy Forest to spot fossa and lemurs",
            "Relax on the beach in Morondava",
        ],
    },
    # Isalo National Park
    {
        "holiday_id": 18,
        "about": "Isalo is a land of sandstone cliffs, deep canyons and natural swimming pools. Ring-tailed lemurs are easy to spot, and the views across the grasslands are spectacular.",
        "time_to_travel": "April to October",
        "stay": "Lodges in Ranohira, near the park entrance",
        "direction": "About 12 hours by road from Antananarivo, or fly to Toliara",
        "price": 80,
        "todo": [
            "Swim in the Piscine Naturelle rock pool",
            "Hike through the Canyon des Singes",
            "Watch the sunset at the 'Window of Isalo'",
            "Spot ring-tailed and sifaka lemurs",
        ],
    },
    # Île Sainte-Marie
    {
        "holiday_id": 19,
        "about": "A long, quiet island fringed with palm-lined beaches. From July to September humpback whales come to its calm waters, and the island is also known for its old pirate cemetery.",
        "time_to_travel": "July to September for whales",
        "stay": "Beach bungalows and small hotels",
        "direction": "Fly from Antananarivo or take a ferry from Soanierana Ivongo",
        "price": 85,
        "todo": [
            "Watch humpback whales (July to September)",
            "Visit the pirate cemetery",
            "Swim at Île aux Nattes, a small island to the south",
            "Explore the island by bike or scooter",
        ],
    },
    # Andasibe-Mantadia
    {
        "holiday_id": 20,
        "about": "A rainforest park famous for the indri, the largest lemur, whose haunting calls echo through the trees each morning. Chameleons, frogs and orchids are found all over the park.",
        "time_to_travel": "September to December",
        "stay": "Forest lodges near the park entrance",
        "direction": "About 3 to 4 hours by road from Antananarivo",
        "price": 70,
        "todo": [
            "Hear and see the indri lemurs",
            "Take a night walk to find chameleons and frogs",
            "Visit Lemur Island at Vakona",
            "Hike to waterfalls in the Mantadia section",
        ],
    },
    # Tsingy de Bemaraha
    {
        "holiday_id": 21,
        "about": "A UNESCO World Heritage Site of razor-sharp limestone pinnacles. Visitors cross rope bridges and climb ladders through a stone forest found nowhere else on Earth.",
        "time_to_travel": "May to November (closed in the rainy season)",
        "stay": "Lodges and camps in Bekopaka",
        "direction": "A long 4x4 drive from Morondava (about 8 to 10 hours)",
        "price": 75,
        "todo": [
            "Cross suspension bridges over the Grand Tsingy",
            "Take a canoe trip through the Manambolo Gorge",
            "Spot Decken's sifaka lemurs",
            "Explore caves in the Petit Tsingy",
        ],
    },
    # The Savoy
    {
        "holiday_id": 22,
        "about": "The Savoy opened in 1889 as London's first luxury hotel, overlooking the River Thames. It is known for its Art Deco style, the American Bar and the Savoy Grill.",
        "time_to_travel": "May to September",
        "stay": "Rooms and suites with river or city views",
        "direction": "Charing Cross or Embankment stations are a short walk away",
        "price": 650,
        "todo": [
            "Take afternoon tea in the Thames Foyer",
            "Have a cocktail at the famous American Bar",
            "See a show in nearby Covent Garden and the West End",
            "Walk along the Thames to the London Eye",
        ],
    },
    # The Ritz London
    {
        "holiday_id": 23,
        "about": "The Ritz opened in 1906 on Piccadilly, next to Green Park. Its Palm Court is world-famous for afternoon tea, and the hotel is a symbol of London glamour.",
        "time_to_travel": "May to September",
        "stay": "Louis XVI-style rooms and suites",
        "direction": "Green Park station is right outside",
        "price": 750,
        "todo": [
            "Enjoy afternoon tea in the Palm Court",
            "Walk through Green Park to Buckingham Palace",
            "Shop on Bond Street and in Fortnum & Mason",
            "Visit the Royal Academy of Arts",
        ],
    },
    # Claridge's
    {
        "holiday_id": 24,
        "about": "Claridge's is a Mayfair landmark famous for its Art Deco interiors. Royalty, film stars and world leaders have stayed here for more than a century.",
        "time_to_travel": "May to September, or December for the famous Christmas tree",
        "stay": "Art Deco rooms and suites",
        "direction": "Bond Street station is a 5-minute walk",
        "price": 800,
        "todo": [
            "Have afternoon tea in the Foyer",
            "Shop on Bond Street and Oxford Street",
            "Explore the art galleries of Mayfair",
            "Walk to Hyde Park",
        ],
    },
    # The Langham
    {
        "holiday_id": 25,
        "about": "The Langham opened in 1865 as one of Europe's first grand hotels. It sits between Oxford Street and Regent's Park and is known for its Palm Court afternoon tea.",
        "time_to_travel": "May to September",
        "stay": "Classic rooms and suites",
        "direction": "Oxford Circus station is a 5-minute walk",
        "price": 450,
        "todo": [
            "Take afternoon tea in the Palm Court",
            "Stroll through Regent's Park",
            "Shop on Oxford Street and Regent Street",
            "Visit Madame Tussauds and Sherlock Holmes Museum",
        ],
    },
    # The Dorchester
    {
        "holiday_id": 26,
        "about": "Opened in 1931, The Dorchester overlooks Hyde Park from Park Lane. It is known for its fine dining and elegant afternoon tea in The Promenade.",
        "time_to_travel": "May to September",
        "stay": "Rooms and suites, many with Hyde Park views",
        "direction": "Hyde Park Corner and Marble Arch stations are close by",
        "price": 700,
        "todo": [
            "Have afternoon tea in The Promenade",
            "Walk or cycle in Hyde Park",
            "Shop in Mayfair and Knightsbridge",
            "Visit the museums in South Kensington",
        ],
    },
    # Corinthia London
    {
        "holiday_id": 27,
        "about": "Corinthia London is a grand Victorian building close to Trafalgar Square and the River Thames. It has one of the city's largest hotel spas.",
        "time_to_travel": "May to September",
        "stay": "Spacious rooms and suites",
        "direction": "Embankment station is a 2-minute walk",
        "price": 600,
        "todo": [
            "Relax in the hotel's large spa",
            "Visit Trafalgar Square and the National Gallery",
            "See Big Ben and the Houses of Parliament",
            "Ride the London Eye across the river",
        ],
    },
    # St Pancras London Hotel
    {
        "holiday_id": 28,
        "about": "A Gothic Revival masterpiece built as the Midland Grand Hotel in 1873. It sits on top of St Pancras station, where Eurostar trains leave for Paris.",
        "time_to_travel": "All year",
        "stay": "Rooms in the historic building or the modern wing",
        "direction": "Directly above King's Cross St Pancras station",
        "price": 300,
        "todo": [
            "Admire the grand staircase and red-brick Gothic building",
            "Visit the British Library next door",
            "Explore the canals and shops at Coal Drops Yard",
            "Catch a Eurostar to Paris for the day",
        ],
    },
    # Shangri-La The Shard
    {
        "holiday_id": 29,
        "about": "This hotel occupies floors 34 to 52 of The Shard, the tallest building in the UK. Every room has floor-to-ceiling windows with views across London.",
        "time_to_travel": "All year",
        "stay": "Rooms high up in the tower with city views",
        "direction": "London Bridge station is next door",
        "price": 550,
        "todo": [
            "Swim in the UK's highest infinity pool",
            "Visit The View from The Shard",
            "Eat your way around Borough Market",
            "Walk across Tower Bridge to the Tower of London",
        ],
    },
    # Gleneagles
    {
        "holiday_id": 30,
        "about": "Gleneagles is a grand country estate in the Scottish Highlands, opened in 1924. It has three championship golf courses and hosted the Ryder Cup in 2014.",
        "time_to_travel": "May to September",
        "stay": "Rooms and suites in the main house",
        "direction": "Gleneagles railway station is close by; about 1 hour from Edinburgh",
        "price": 450,
        "todo": [
            "Play golf on one of three championship courses",
            "Try falconry, fishing or horse riding",
            "Relax in the spa",
            "Explore the Scottish countryside",
        ],
    },
    # The Balmoral
    {
        "holiday_id": 31,
        "about": "The Balmoral is a Victorian landmark on Princes Street with a famous clock tower. It overlooks Edinburgh Castle and the Old Town, and J.K. Rowling finished the last Harry Potter book here.",
        "time_to_travel": "May to September",
        "stay": "Rooms and suites, many with castle views",
        "direction": "Right next to Edinburgh Waverley station",
        "price": 400,
        "todo": [
            "Visit Edinburgh Castle and the Royal Mile",
            "Climb Arthur's Seat for views over the city",
            "Enjoy afternoon tea in the Palm Court",
            "See the Edinburgh Festival in August",
        ],
    },
    # Lake District
    {
        "holiday_id": 32,
        "about": "England's largest national park, with lakes, mountains and stone villages. It became a UNESCO World Heritage Site in 2017 and inspired the poet William Wordsworth.",
        "time_to_travel": "May to September",
        "stay": "Country inns, B&Bs and lakeside hotels",
        "direction": "Trains run from London to Windermere in about 3.5 hours",
        "price": 120,
        "todo": [
            "Take a boat cruise on Lake Windermere",
            "Hike up Scafell Pike, England's highest mountain",
            "Visit Beatrix Potter's home, Hill Top",
            "Explore the villages of Grasmere and Ambleside",
        ],
    },
    # Hôtel Ritz Paris
    {
        "holiday_id": 33,
        "about": "The Ritz Paris opened in 1898 on the elegant Place Vendôme. Coco Chanel lived here for more than 30 years, and its Bar Hemingway is one of the most famous bars in the world.",
        "time_to_travel": "April to June and September to October",
        "stay": "Rooms and suites decorated in classic French style",
        "direction": "Opéra and Tuileries metro stations are close by",
        "price": 1500,
        "todo": [
            "Have a drink at Bar Hemingway",
            "Take afternoon tea in the Salon Proust",
            "Shop at the jewellers on Place Vendôme",
            "Walk to the Louvre and the Tuileries Garden",
        ],
    },
    # Le Meurice
    {
        "holiday_id": 34,
        "about": "Le Meurice faces the Tuileries Garden, a short walk from the Louvre. Its gold-and-crystal interiors are inspired by the Palace of Versailles.",
        "time_to_travel": "April to June and September to October",
        "stay": "Rooms and suites, some with garden views",
        "direction": "Tuileries metro station is right outside",
        "price": 1100,
        "todo": [
            "Visit the Louvre, five minutes' walk away",
            "Stroll through the Tuileries Garden",
            "See the Musée de l'Orangerie's water lilies",
            "Dine at the hotel's elegant restaurant",
        ],
    },
    # Hôtel Lutetia
    {
        "holiday_id": 35,
        "about": "The Lutetia opened in 1910 and is the only grand hotel on the Left Bank. Its Art Nouveau and Art Deco design sits in the stylish Saint-Germain-des-Prés district.",
        "time_to_travel": "April to June and September to October",
        "stay": "Rooms and suites with Art Deco touches",
        "direction": "Sèvres-Babylone metro station is next door",
        "price": 900,
        "todo": [
            "Explore the cafés of Saint-Germain-des-Prés",
            "Shop at Le Bon Marché department store",
            "Walk in the Luxembourg Gardens",
            "Visit the Musée d'Orsay",
        ],
    },
    # Hôtel de Crillon
    {
        "holiday_id": 36,
        "about": "An 18th-century palace on the Place de la Concorde, at the bottom of the Champs-Élysées. It has hosted kings, presidents and film stars.",
        "time_to_travel": "April to June and September to October",
        "stay": "Rooms and suites overlooking the Place de la Concorde",
        "direction": "Concorde metro station is right outside",
        "price": 1300,
        "todo": [
            "Walk up the Champs-Élysées to the Arc de Triomphe",
            "Take a river cruise on the Seine",
            "See the Eiffel Tower lit up at night",
            "Relax in the hotel's spa and pool",
        ],
    },
    # Four Seasons George V
    {
        "holiday_id": 37,
        "about": "Just off the Champs-Élysées, the George V is famous for its huge flower displays and its restaurants, which hold several Michelin stars between them.",
        "time_to_travel": "April to June and September to October",
        "stay": "Rooms and suites, some with Eiffel Tower views",
        "direction": "George V metro station is a 3-minute walk",
        "price": 1400,
        "todo": [
            "Dine at Le Cinq, the hotel's Michelin-starred restaurant",
            "Visit the Arc de Triomphe",
            "Shop on Avenue Montaigne",
            "Take a boat trip on the Seine",
        ],
    },
    # Hôtel Plaza Athénée
    {
        "holiday_id": 38,
        "about": "With its famous red awnings, the Plaza Athénée sits on Avenue Montaigne among the great fashion houses. Many rooms look out towards the Eiffel Tower.",
        "time_to_travel": "April to June and September to October",
        "stay": "Rooms and suites, many with Eiffel Tower views",
        "direction": "Alma-Marceau metro station is a 3-minute walk",
        "price": 1300,
        "todo": [
            "Shop at the fashion houses on Avenue Montaigne",
            "Walk to the Eiffel Tower along the Seine",
            "Visit the Grand Palais",
            "Have tea in the Galerie",
        ],
    },
    # Burj Al Arab
    {
        "holiday_id": 39,
        "about": "Shaped like the sail of a ship, the Burj Al Arab stands on its own island off Jumeirah Beach. Every room is a two-floor suite, and it is one of the most famous hotels in the world.",
        "time_to_travel": "November to March",
        "stay": "Duplex suites with sea views",
        "direction": "About 25 minutes by road from Dubai International Airport",
        "price": 1400,
        "todo": [
            "Dine at the underwater-themed restaurant",
            "Relax on the private beach",
            "Visit the Wild Wadi Waterpark next door",
            "Watch the sunset from the terrace",
        ],
    },
    # Atlantis, The Palm
    {
        "holiday_id": 40,
        "about": "Atlantis sits at the very end of the Palm Jumeirah, the famous palm-shaped island. It has one of the world's biggest waterparks and a huge aquarium.",
        "time_to_travel": "November to March",
        "stay": "Rooms and suites with sea or palm views",
        "direction": "About 35 minutes by road from Dubai airport, or the Palm Monorail",
        "price": 450,
        "todo": [
            "Ride the slides at Aquaventure Waterpark",
            "See sharks and rays at the Lost Chambers Aquarium",
            "Swim with dolphins at Dolphin Bay",
            "Relax on the hotel's private beach",
        ],
    },
    # Jumeirah Beach Hotel
    {
        "holiday_id": 41,
        "about": "Shaped like a breaking wave, this beach resort sits next to the Burj Al Arab. It is great for families, with free access to the Wild Wadi Waterpark.",
        "time_to_travel": "November to March",
        "stay": "Rooms and suites, all with sea views",
        "direction": "About 25 minutes by road from Dubai airport",
        "price": 400,
        "todo": [
            "Spend the day at Wild Wadi Waterpark",
            "Swim on the long private beach",
            "Try water sports like jet skiing and paddle boarding",
            "Shop at Souk Madinat Jumeirah",
        ],
    },
    # Madinat Jumeirah
    {
        "holiday_id": 42,
        "about": "A resort built like an old Arabian town, with canals, wind towers and a traditional-style souk. Abra boats carry guests between the hotels and restaurants.",
        "time_to_travel": "November to March",
        "stay": "Rooms in palace-style hotels or summer houses",
        "direction": "About 25 minutes by road from Dubai airport",
        "price": 350,
        "todo": [
            "Ride an abra boat along the canals",
            "Shop at Souk Madinat Jumeirah",
            "Dine by the water with views of the Burj Al Arab",
            "Visit the Dubai Mall and Burj Khalifa",
        ],
    },
    # Kurumba Maldives
    {
        "holiday_id": 43,
        "about": "Kurumba was the first resort in the Maldives, opened in 1972. It is only a 10-minute boat ride from the airport, with white beaches and a colourful house reef.",
        "time_to_travel": "November to April",
        "stay": "Beach villas and pool villas",
        "direction": "10-minute speedboat ride from Velana International Airport",
        "price": 450,
        "todo": [
            "Snorkel on the house reef",
            "Try diving with the resort's dive centre",
            "Enjoy a sunset fishing trip",
            "Visit the capital, Malé, nearby",
        ],
    },
    # Huvafen Fushi
    {
        "holiday_id": 44,
        "about": "A luxury island resort with private overwater villas, each with its own plunge pool. It is famous for having one of the world's first underwater spas.",
        "time_to_travel": "November to April",
        "stay": "Overwater bungalows and beach villas with plunge pools",
        "direction": "About 30 minutes by speedboat from the airport",
        "price": 1200,
        "todo": [
            "Have a treatment in the underwater spa",
            "Snorkel with turtles and reef fish",
            "Go on a dolphin-watching cruise",
            "Dine on a private sandbank",
        ],
    },
    # Meeru Island
    {
        "holiday_id": 45,
        "about": "Meeru is one of the larger resort islands in the Maldives, with long white beaches, a lagoon and a choice of beach and water villas.",
        "time_to_travel": "November to April",
        "stay": "Beach villas and overwater villas",
        "direction": "About 1 hour by speedboat from the airport",
        "price": 380,
        "todo": [
            "Swim in the lagoon",
            "Snorkel or dive on the reef",
            "Play golf on the island's small course",
            "Try kayaking and windsurfing",
        ],
    },


    ]
    # for places in location:
    #     loc=HolidayDetails(**places)
    #     db.session.add(loc)
    #     db.session.flush()
        
    # db.session.commit()
    # print('Successful')

    total=HolidayDetails.query.filter(
    HolidayDetails.details_id > 44
    ).delete(synchronize_session=False)
    db.session.commit()
    print(f"{total} record deleted")


  

    

   



