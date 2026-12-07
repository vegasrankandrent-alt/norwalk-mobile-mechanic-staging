"""All site copy lives here. Edit text, services and cities in this file, then run build.py."""

BRAND = "Norwalk Mobile Mechanic"
PHONE = "(562) 568-5425"          
PHONE_TEL = "+15625685425"
EMAIL = "admin@norwalkmobilemechanic.com"
STREET = "11825 Firestone Blvd"
# Quote forms are sent by Web3Forms (web3forms.com). FORM_KEY is the Web3Forms access key for this address.
FORM_KEY = "a70c8fdf-9ed1-4ad7-a73b-4da01b8fcb2a"
# After the first test submission, FormSubmit emails an activation link plus a random alias -
# paste that alias here (e.g. "a1b2c3d4e5...") to hide the real email from page source.
FORM_EMAIL = "admin@norwalkmobilemechanic.com"
HOURS = "Mon–Sat 7:00am–7:00pm"
HOURS_SCHEMA = ["Mo-Sa 07:00-19:00"]
CITY, STATE, ZIP = "Norwalk", "CA", "90650"
NORWALK_ZIPS = "90650, 90651, 90652"

# Pexels photo IDs (free to use, hotlinked from images.pexels.com)
IMG = {
    "hero": (5835355, "Mobile mechanic checking a car engine with the hood open on a street"),
    "roadside": (5835359, "Two mechanics repairing an engine on a car parked at the roadside"),
    "roadside2": (5835350, "Mechanic and driver looking at an engine problem under the hood"),
    "roadside3": (5835356, "Mechanic inspecting engine parts on a car parked curbside"),
    "wrench": (6720517, "Auto mechanic holding a wrench over a toolbox"),
    "tools": (8985910, "Mechanic organizing a professional tool set"),
    "handoff": (9518249, "Hands passing a wrench during an outdoor car repair"),
    "engine": (8103925, "Two people examining a car engine outdoors"),
    "hood": (4481934, "Working under the hood of a car in a garage"),
}

SERVICES = [
    {
        "slug": "mobile-brake-repair",
        "name": "Mobile Brake Repair",
        "short": "Pads, rotors, calipers and brake fluid replaced in your driveway.",
        "kw": "mobile brake repair in Norwalk, CA",
        "title": "Mobile Brake Repair Norwalk CA | Pads & Rotors at Your Home",
        "meta": "Squealing or grinding brakes? Our mobile mechanics replace brake pads, rotors and calipers at your home or work in Norwalk, CA. Call (562) 568-5425 for a quote.",
        "img": "roadside",
        "intro": [
            "Brakes are the one system you can't afford to put off. Our mobile mechanics bring the parts and tools to your driveway, apartment lot or workplace in Norwalk and replace worn pads, rotors and calipers on the spot, so you never have to drive a car with questionable brakes to a shop.",
            "Most front or rear pad-and-rotor jobs are finished in one visit. We inspect the whole system while we're there, including hoses, lines and fluid condition, and tell you honestly what needs attention now and what can wait.",
        ],
        "signs": ["Squealing or squeaking when you stop", "Grinding metal-on-metal noise", "Vibration or pulsing in the brake pedal", "Car pulls to one side when braking", "Soft or spongy pedal", "Brake warning light on the dash"],
        "includes": ["Brake pad replacement (front and rear)", "Rotor replacement or resurfacing advice", "Caliper and bracket replacement", "Brake fluid flush and bleed", "Brake hose and hardware inspection", "Road test after the repair"],
        "faqs": [
            ("Can brakes really be replaced at my house?", "Yes. Pad, rotor and caliper work only needs a flat, safe spot to jack up the car. A driveway, carport or parking space usually works fine."),
            ("How long does a mobile brake job take?", "A single axle of pads and rotors typically takes about one to two hours. Both axles or caliper work takes longer."),
            ("Do I need new rotors every time I replace pads?", "Not always. We measure the rotors and check for warping or deep scoring, then tell you whether replacement is needed."),
        ],
    },
    {
        "slug": "car-battery-replacement",
        "name": "Car Battery Replacement",
        "short": "Battery testing, replacement and terminal repair wherever you're stuck.",
        "kw": "mobile car battery replacement in Norwalk, CA",
        "title": "Car Battery Replacement Norwalk CA | Mobile Battery Service",
        "meta": "Car won't start? We test and replace car batteries at your home, work or parking lot in Norwalk, CA. Fast mobile battery service. Call (562) 568-5425.",
        "img": "roadside2",
        "intro": [
            "A dead battery always seems to happen at the worst time: in the morning before work, or in a parking lot at night. Instead of waiting on a tow, call us. We come to you anywhere in Norwalk, test the battery and charging system, and install a new battery if yours is done.",
            "Southern California heat is hard on batteries, and many only last a few years here. We also check the alternator and starter so you aren't buying a new battery for a problem it won't fix.",
        ],
        "signs": ["Slow or labored engine crank", "Clicking sound when you turn the key", "Dim headlights or dash lights", "Battery warning light", "Corroded or crusty battery terminals", "Battery is more than three to four years old"],
        "includes": ["Battery and charging system test", "New battery supplied and installed", "Terminal cleaning and cable repair", "Alternator output check", "Memory saver to protect radio and settings when possible", "Old battery disposal"],
        "faqs": [
            ("How do I know if it's the battery or the alternator?", "We load-test the battery and measure alternator output on site. If the battery tests good but isn't being charged, the alternator is the likely culprit."),
            ("How fast can you get to me?", "Response time depends on the day's schedule and where you are. Call (562) 568-5425 and we'll give you an honest arrival window."),
            ("Do you take the old battery?", "Yes, we take the old battery for proper recycling."),
        ],
    },
    {
        "slug": "check-engine-light-diagnostics",
        "name": "Check Engine Light Diagnostics",
        "short": "Professional scan tools and real troubleshooting, not just a code read.",
        "kw": "check engine light diagnostics in Norwalk, CA",
        "title": "Check Engine Light Diagnostics Norwalk CA | Mobile Car Diagnostic",
        "meta": "Check engine light on? Our mobile mechanics diagnose the real cause at your location in Norwalk, CA, from misfires to sensors to emissions. Call (562) 568-5425.",
        "img": "engine",
        "intro": [
            "A check engine light can mean anything from a loose gas cap to a misfire that's damaging your catalytic converter. A free code read at a parts store tells you where to start, not what's actually wrong. Our mobile diagnostics go further: we scan the codes, review live data and test the suspect parts so you get a clear answer before you spend money on repairs.",
            "Many problems we find can be fixed during the same visit. If the repair needs a shop lift or special equipment, we'll tell you straight and explain your options.",
        ],
        "signs": ["Solid or flashing check engine light", "Rough idle or engine misfire", "Drop in fuel economy", "Hesitation when accelerating", "Failed smog check", "Unusual smells or smoke"],
        "includes": ["OBD-II scan with professional tools", "Live sensor data review", "Ignition and fuel system testing", "Vacuum leak and sensor checks", "Written explanation of findings", "Repair quote before any work"],
        "faqs": [
            ("Is it safe to drive with the check engine light on?", "If the light is flashing, stop driving as soon as it's safe; that usually means a severe misfire. A steady light is less urgent but should be checked soon."),
            ("Will clearing the code fix the problem?", "No. Clearing the code only turns the light off. If the fault is still there, it will come back."),
            ("Can you help before a smog check?", "Yes. We can diagnose and repair many issues that cause a car to fail or not be ready for a California smog check."),
        ],
    },
    {
        "slug": "mobile-oil-change",
        "name": "Mobile Oil Change",
        "short": "Oil and filter service at your home or office, with a quick multi-point check.",
        "kw": "mobile oil change in Norwalk, CA",
        "title": "Mobile Oil Change Norwalk CA | We Come to Your Home or Office",
        "meta": "Skip the lube shop line. We do synthetic and conventional oil changes at your home or workplace in Norwalk, CA. Call (562) 568-5425 to book.",
        "img": "hood",
        "intro": [
            "Waiting at a quick-lube shop eats up your Saturday. With our mobile oil change, we come to your home or office in Norwalk, change the oil and filter, and you never have to leave your day.",
            "We use the oil type and weight your manufacturer recommends, and every oil change includes a quick look at fluids, belts, tires and lights, so small problems get caught early.",
        ],
        "signs": ["Oil change reminder or maintenance light", "Past the mileage on your window sticker", "Dark, gritty oil on the dipstick", "Engine sounds louder than usual", "Oil pressure warning light (stop driving and call)", "Planning a long road trip"],
        "includes": ["Full synthetic, synthetic blend or conventional oil", "New oil filter", "Fluid level top-off", "Belt and hose visual check", "Tire pressure check", "Used oil taken for proper recycling"],
        "faqs": [
            ("Is a mobile oil change messy?", "No. We use drip mats and drain containers and take all used oil and filters with us."),
            ("How often should I change my oil?", "Follow your owner's manual. Many modern cars on synthetic oil go several thousand miles or more between changes, but driving conditions matter."),
            ("Can you service my whole family's cars at once?", "Yes. Multi-car appointments at the same address are easy to schedule."),
        ],
    },
    {
        "slug": "starter-alternator-repair",
        "name": "Starter & Alternator Repair",
        "short": "No-start and charging problems diagnosed and fixed on site.",
        "kw": "starter and alternator repair in Norwalk, CA",
        "title": "Starter & Alternator Repair Norwalk CA | Mobile Mechanic",
        "meta": "Car won't crank or the battery keeps dying? We replace starters and alternators at your location in Norwalk, CA. No tow needed. Call (562) 568-5425.",
        "img": "roadside3",
        "intro": [
            "When your car won't start, the battery gets blamed first, but a failing starter or alternator is often the real cause. We test the full starting and charging system right where your car is parked, then replace the bad part on the spot when it's accessible.",
            "Skipping the tow truck saves you money and a lot of hassle, especially when the car is stuck at home or in a work parking lot.",
        ],
        "signs": ["Single click but no crank", "Grinding noise when starting", "Battery keeps dying even after replacement", "Flickering or dimming lights while driving", "Battery or charging warning light", "Whining noise from the engine bay"],
        "includes": ["Starting and charging system test", "Starter motor replacement", "Alternator replacement", "Serpentine belt inspection or replacement", "Wiring and ground connection check", "Battery test after the repair"],
        "faqs": [
            ("Can every starter be replaced in a driveway?", "Most can. A few vehicles have starters buried deep in the engine, and we'll tell you up front if a job is better suited to a shop."),
            ("Do you use new or remanufactured parts?", "We can quote both so you can choose between price and warranty."),
            ("What if my car is stuck in a parking lot?", "That's a normal call for us, as long as the lot allows the work and there's a safe, level spot."),
        ],
    },
    {
        "slug": "pre-purchase-car-inspection",
        "name": "Pre-Purchase Car Inspection",
        "short": "Know what you're buying before you hand over the cash.",
        "kw": "pre-purchase car inspection in Norwalk, CA",
        "title": "Pre-Purchase Car Inspection Norwalk CA | Used Car Inspection",
        "meta": "Buying a used car? We meet you at the seller's location in Norwalk, CA and inspect the engine, brakes, suspension and more before you buy. Call (562) 568-5425.",
        "img": "wrench",
        "intro": [
            "A used car can look perfect and still hide expensive problems. We meet you at the seller's home or the dealership lot anywhere around Norwalk and give the car a thorough inspection before you commit.",
            "You get a plain-English rundown of what we found, from leaks and worn brakes to stored trouble codes, so you can walk away, negotiate a better price or buy with confidence.",
        ],
        "signs": ["Buying from a private seller", "Car sold 'as-is'", "Price seems too good to be true", "No service records available", "Buying a car out of the area", "Major purchase and you want peace of mind"],
        "includes": ["Engine and transmission check", "Computer scan for stored and pending codes", "Brake, tire and suspension inspection", "Fluid leak and condition check", "Lights, AC and electrical test", "Test drive with the seller's permission"],
        "faqs": [
            ("Will the seller let you inspect the car?", "Honest sellers almost always agree. If a seller refuses an inspection, treat that as a warning sign."),
            ("How long does the inspection take?", "Usually around an hour, depending on the vehicle."),
            ("Can you inspect cars at dealerships?", "Yes, as long as the dealership allows an independent inspection on its lot."),
        ],
    },
    {
        "slug": "car-ac-repair",
        "name": "Car AC Repair",
        "short": "AC diagnosis, leak checks and repairs to keep you cool in SoCal heat.",
        "kw": "mobile car AC repair in Norwalk, CA",
        "title": "Car AC Repair Norwalk CA | Mobile Auto Air Conditioning Service",
        "meta": "AC blowing warm? Our mobile mechanics diagnose and repair car air conditioning at your location in Norwalk, CA. Call (562) 568-5425 for service.",
        "img": "roadside",
        "intro": [
            "Summer traffic on the 5 and 605 is miserable without working air conditioning. We diagnose car AC problems at your location in Norwalk, from low refrigerant and leaks to failed compressors, clutches, blend doors and cooling fans.",
            "Topping off refrigerant without finding the leak is a short-term fix. We find the cause first so the repair actually lasts.",
        ],
        "signs": ["AC blows warm or only slightly cool", "Cooling cuts in and out", "Clicking or rattling when the AC is on", "Musty smell from the vents", "Weak airflow from the vents", "Water on the passenger floor"],
        "includes": ["AC performance and pressure test", "Leak detection", "Compressor and clutch diagnosis", "Condenser fan check", "Cabin air filter replacement", "Repair quote before any work"],
        "faqs": [
            ("Why does my AC work on the freeway but not at stoplights?", "That often points to a cooling fan or condenser airflow problem, or a system that's low on refrigerant."),
            ("Is a recharge enough?", "Only if the system is sealed. If refrigerant is low, there's a leak somewhere, and it should be found."),
            ("Can you replace a compressor on site?", "In many cases, yes. We'll explain what the job involves after diagnosing the system."),
        ],
    },
    {
        "slug": "cooling-system-radiator-repair",
        "name": "Cooling System & Radiator Repair",
        "short": "Overheating fixes: radiators, hoses, thermostats and water pumps.",
        "kw": "radiator and cooling system repair in Norwalk, CA",
        "title": "Radiator & Overheating Repair Norwalk CA | Mobile Mechanic",
        "meta": "Car overheating or leaking coolant? We repair radiators, hoses, thermostats and water pumps at your location in Norwalk, CA. Call (562) 568-5425.",
        "img": "roadside2",
        "intro": [
            "An engine that overheats can be damaged in minutes. If your temperature gauge is climbing or you see coolant under the car, park it and call us. Driving it to a shop can turn a cheap hose into a blown head gasket.",
            "We pressure-test the cooling system to find the leak, then replace the radiator, hoses, thermostat or water pump right where the car sits.",
        ],
        "signs": ["Temperature gauge in the red", "Steam from under the hood", "Green, orange or pink puddle under the car", "Sweet smell after driving", "Heater blows cold in winter", "Coolant reservoir keeps going low"],
        "includes": ["Cooling system pressure test", "Radiator replacement", "Upper and lower hose replacement", "Thermostat replacement", "Water pump diagnosis and replacement", "Coolant flush and refill"],
        "faqs": [
            ("Can I keep driving if my car is overheating?", "No. Pull over safely and turn off the engine. Continued driving can warp the cylinder head."),
            ("Is it safe to open the radiator cap?", "Never open it while the engine is hot; the coolant is under pressure and can cause burns."),
            ("How do I know if it's a head gasket?", "We run tests to rule out simpler causes first. Many overheating problems turn out to be hoses, thermostats or fans."),
        ],
    },
]

CITIES = [
    {
        "slug": "cerritos-ca", "name": "Cerritos", "zips": "90703", "dir": "just south of Norwalk",
        "roads": "the 91 and 605 freeways, Artesia Blvd and Bloomfield Ave",
        "spots": "Cerritos Auto Square, Los Cerritos Center and the Cerritos Center for the Performing Arts",
        "img": "roadside3",
        "local": "Cerritos drivers tend to keep their cars a long time and care about them, but dealership service departments can mean long waits and higher prices. A mobile mechanic gives you the same quality work in your own driveway, whether you're near Cerritos Regional Park or in a cul-de-sac off Del Amo Blvd.",
    },
    {
        "slug": "downey-ca", "name": "Downey", "zips": "90239, 90240, 90241, 90242", "dir": "west of Norwalk",
        "roads": "the 5, 105 and 605 freeways, Firestone Blvd and Lakewood Blvd",
        "spots": "Stonewood Center, the Columbia Memorial Space Center and Downey's historic downtown",
        "img": "roadside",
        "local": "Downey has a mix of older homes with long driveways and busy apartment complexes along Firestone and Paramount. We work in both. If your car won't start in the Stonewood Center lot or you'd rather get brakes done at home on a weekday, we'll come to you.",
    },
    {
        "slug": "santa-fe-springs-ca", "name": "Santa Fe Springs", "zips": "90670", "dir": "north of Norwalk",
        "roads": "the 5 and 605 freeways, Telegraph Rd and Florence Ave",
        "spots": "the Santa Fe Springs Swap Meet, Heritage Park and the city's large industrial and business districts",
        "img": "tools",
        "local": "A lot of our Santa Fe Springs calls come from people who work there. With so many warehouses and business parks along Telegraph Rd and Slauson Ave, it's easy to have your oil changed or battery replaced in the employee lot while you're on the clock, with the property's permission. We also serve fleet and work vehicles.",
    },
    {
        "slug": "bellflower-ca", "name": "Bellflower", "zips": "90706, 90707", "dir": "southwest of Norwalk",
        "roads": "the 91 and 605 freeways, Bellflower Blvd and Alondra Blvd",
        "spots": "Thompson Park, the Bellflower town center and Simms Park",
        "img": "handoff",
        "local": "Bellflower neighborhoods are packed with apartments and condos where there's no room to work on a car yourself and getting to a shop means losing a day. We handle brakes, batteries, diagnostics and more right in your parking space whenever the property allows it.",
    },
    {
        "slug": "la-mirada-ca", "name": "La Mirada", "zips": "90637, 90638, 90639", "dir": "east of Norwalk",
        "roads": "the 5 freeway, Imperial Hwy, Valley View Ave and La Mirada Blvd",
        "spots": "Biola University, the La Mirada Theatre for the Performing Arts and the La Mirada Regional Aquatics Center",
        "img": "engine",
        "local": "From families near La Mirada Regional Park to Biola students with a car that won't start, La Mirada drivers count on us for honest, on-site repairs. Our pre-purchase inspections are especially popular with students and parents shopping for an affordable used car.",
    },
    {
        "slug": "artesia-ca", "name": "Artesia", "zips": "90701, 90702", "dir": "south of Norwalk",
        "roads": "the 91 freeway, Pioneer Blvd and South St",
        "spots": "the restaurants and shops of Pioneer Blvd's Little India district and Artesia Park",
        "img": "roadside2",
        "local": "Artesia is small, and parking can be tight, especially around Pioneer Blvd. That's exactly why a mobile mechanic makes sense: we come to your home or business, do the work in your space and keep your day moving.",
    },
    {
        "slug": "whittier-ca", "name": "Whittier", "zips": "90601, 90602, 90603, 90604, 90605, 90606", "dir": "northeast of Norwalk",
        "roads": "the 605 freeway, Whittier Blvd, Washington Blvd and Colima Rd",
        "spots": "Uptown Whittier, Whittier College and the Whittwood Town Center",
        "img": "hood",
        "local": "Whittier's hills and older streets are tough on brakes and cooling systems, and plenty of classic and older daily drivers here need regular attention. We serve Whittier homes from Uptown to the neighborhoods off Colima Rd and Mulberry Dr.",
    },
    {
        "slug": "lakewood-ca", "name": "Lakewood", "zips": "90712, 90713, 90715", "dir": "southwest of Norwalk",
        "roads": "the 605 and 91 freeways, Lakewood Blvd and Del Amo Blvd",
        "spots": "the Lakewood Center mall, Mayfair Park and Bolivar Park",
        "img": "wrench",
        "local": "Lakewood's tidy single-family streets and wide driveways are perfect for mobile repairs. Most brake jobs, battery swaps and oil changes can be done while you're at home, without the trip to a shop.",
    },
    {
        "slug": "hawaiian-gardens-ca", "name": "Hawaiian Gardens", "zips": "90716", "dir": "south of Norwalk near the Lakewood and Cerritos border",
        "roads": "Carson St, Norwalk Blvd and the nearby 605 freeway",
        "spots": "Lee Ware Park and the shops along Carson St",
        "img": "roadside3",
        "local": "Hawaiian Gardens is one of the smallest cities in LA County, and many residents don't have a full-service repair shop nearby. We bring the shop to you, handling everything from dead batteries to overheating and check engine lights.",
    },
]
