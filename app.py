from flask import Flask, jsonify, render_template_string, request
import sqlite3

app = Flask(__name__)
DB = "chronos.db"

# ============================================================
# CHRONOS 3.0 — GLOBAL HISTORICAL ATLAS
# ============================================================

CIVILIZATIONS = [

# ============================================================
# INDIA — DEEP HISTORICAL TIMELINE
# ============================================================

("India","Mehrgarh / Early Farming",-7000,-2600,
 "Mehrgarh","Early Indo-Iranian / local traditions",
 "Neolithic communities",29.38,67.60),

("India","Early Harappan Civilization",-3300,-2600,
 "Harappa region","Early Indus languages",
 "Urbanizing communities",30.60,72.87),

("India","Indus Valley Civilization",-2600,-1900,
 "Harappa / Mohenjo-daro","Indus Script",
 "Urban city-state elites",27.33,68.14),

("India","Late Harappan Period",-1900,-1300,
 "Multiple settlements","Indus traditions",
 "Regional communities",29.00,70.00),

("India","Early Vedic Period",-1500,-1000,
 "Northwestern Indian subcontinent","Vedic Sanskrit",
 "Vedic chiefs",29.00,77.00),

("India","Later Vedic Period",-1000,-600,
 "Kuru-Panchala region","Vedic Sanskrit",
 "Kuru / Panchala rulers",28.60,77.20),

("India","Mahajanapadas",-600,-322,
 "Magadha / Kosala / Avanti","Prakrit / Sanskrit",
 "Mahajanapada rulers",25.61,85.14),

("India","Nanda Empire",-345,-322,
 "Pataliputra","Prakrit / Sanskrit",
 "Nanda rulers",25.61,85.14),

("India","Mauryan Empire",-322,-185,
 "Pataliputra","Prakrit / Sanskrit",
 "Chandragupta Maurya / Ashoka",25.61,85.14),

("India","Satavahana Dynasty",-230,220,
 "Pratishthana","Prakrit",
 "Gautamiputra Satakarni",20.55,75.88),

("India","Indo-Greek Kingdoms",-180,-10,
 "Northwestern India","Greek / Prakrit",
 "Indo-Greek kings",34.01,71.52),

("India","Shunga Dynasty",-185,-73,
 "Pataliputra / Vidisha","Prakrit / Sanskrit",
 "Pushyamitra Shunga",25.31,82.97),

("India","Kushan Empire",30,375,
 "Purushapura / Mathura","Gandhari / Sanskrit",
 "Kanishka",34.01,71.52),

("India","Western Kshatrapas",35,405,
 "Ujjain / Western India","Prakrit / Sanskrit",
 "Rudradaman I",23.18,75.78),

("India","Gupta Empire",320,550,
 "Pataliputra / Ujjain","Sanskrit",
 "Samudragupta / Chandragupta II",25.61,85.14),

("India","Vakataka Dynasty",250,500,
 "Vidarbha","Sanskrit / Prakrit",
 "Pravarasena / Harishena",20.94,77.75),

("India","Pallava Dynasty",275,897,
 "Kanchipuram","Tamil / Sanskrit",
 "Narasimhavarman I",12.83,79.70),

("India","Chalukya Dynasty",543,753,
 "Badami","Kannada / Sanskrit",
 "Pulakeshin II",15.91,75.67),

("India","Harsha's Kingdom",606,647,
 "Kannauj","Sanskrit",
 "Harshavardhana",27.05,79.91),

("India","Rashtrakuta Empire",753,982,
 "Manyakheta","Kannada / Sanskrit",
 "Amoghavarsha I",17.07,76.91),

("India","Pala Empire",750,1161,
 "Pataliputra / Gauda","Sanskrit",
 "Dharmapala",25.13,85.44),

("India","Gurjara-Pratihara Empire",730,1036,
 "Kannauj","Sanskrit",
 "Mihira Bhoja",27.05,79.91),

("India","Chola Empire",850,1279,
 "Thanjavur / Gangaikonda Cholapuram","Tamil / Sanskrit",
 "Rajaraja I / Rajendra I",10.78,79.13),

("India","Hoysala Empire",1026,1343,
 "Halebidu","Kannada / Sanskrit",
 "Vishnuvardhana",13.29,75.99),

("India","Kakatiya Dynasty",1083,1323,
 "Warangal","Telugu / Sanskrit",
 "Rudrama Devi / Prataparudra",17.96,79.59),

("India","Delhi Sultanate",1206,1526,
 "Delhi","Persian / Hindavi",
 "Iltutmish / Alauddin Khalji",28.61,77.20),

("India","Vijayanagara Empire",1336,1646,
 "Hampi","Kannada / Telugu / Tamil / Sanskrit",
 "Krishnadevaraya",15.33,76.46),

("India","Bahmani Sultanate",1347,1527,
 "Gulbarga / Bidar","Persian / Dakhni",
 "Bahman Shah",17.32,76.83),

("India","Mughal Empire",1526,1857,
 "Agra / Delhi","Persian / Hindustani",
 "Babur / Akbar / Shah Jahan / Aurangzeb",27.17,78.00),

("India","Maratha State",1674,1818,
 "Raigad / Pune","Marathi",
 "Shivaji / Peshwas",18.52,73.85),

("India","Mysore Kingdom",1399,1947,
 "Mysore / Srirangapatna","Kannada",
 "Hyder Ali / Tipu Sultan",12.30,76.63),

("India","Sikh Empire",1799,1849,
 "Lahore","Punjabi / Persian",
 "Ranjit Singh",31.52,74.35),

("India","British India",1858,1947,
 "Calcutta / Delhi","English / Regional Languages",
 "British Crown",28.61,77.20),

("India","Republic of India",1947,2026,
 "New Delhi","Hindi / English / Regional Languages",
 "Constitutional Government",28.61,77.20),


# ============================================================
# EUROPE
# ============================================================

("Europe","Minoan Civilization",-3000,-1100,
 "Knossos","Aegean Scripts","Palatial rulers",35.29,25.16),

("Europe","Mycenaean Greece",-1750,-1050,
 "Mycenae","Linear B / Greek","Mycenaean kings",37.73,22.76),

("Europe","Classical Greek World",-800,-146,
 "Athens / City States","Ancient Greek","City-state rulers",37.98,23.72),

("Europe","Macedonian Empire",-336,-323,
 "Pella","Ancient Greek","Alexander the Great",40.76,22.52),

("Europe","Roman Republic",-509,-27,
 "Rome","Latin","Senate / Consuls",41.90,12.49),

("Europe","Roman Empire",-27,476,
 "Rome / Constantinople","Latin / Greek","Roman Emperors",41.90,12.49),

("Europe","Byzantine Empire",330,1453,
 "Constantinople","Greek","Byzantine Emperors",41.00,28.97),

("Europe","Frankish Empire",481,843,
 "Aachen","Latin / Germanic","Charlemagne",50.77,6.08),

("Europe","Holy Roman Empire",962,1806,
 "Central Europe","Latin / German","Holy Roman Emperors",48.13,11.58),

("Europe","Renaissance Europe",1350,1600,
 "Florence / Venice","Italian / Latin","City-state rulers",43.77,11.25),

("Europe","British Empire",1707,1997,
 "London","English","British Monarchs",51.50,-0.12),

("Europe","Modern Europe",1945,2026,
 "Multiple","European Languages","Modern Governments",50.11,10.00),


# ============================================================
# MIDDLE EAST
# ============================================================

("Middle East","Sumer",-3500,-2000,
 "Uruk","Sumerian / Cuneiform","City-state rulers",31.32,45.63),

("Middle East","Akkadian Empire",-2334,-2154,
 "Akkad","Akkadian / Cuneiform","Sargon",33.31,44.36),

("Middle East","Old Babylonian Empire",-1894,-1595,
 "Babylon","Akkadian / Cuneiform","Hammurabi",32.54,44.42),

("Middle East","Neo-Assyrian Empire",-911,-609,
 "Nineveh","Akkadian / Cuneiform","Assyrian kings",36.36,43.15),

("Middle East","Achaemenid Persian Empire",-550,-330,
 "Persepolis","Old Persian / Cuneiform","Cyrus / Darius",29.93,52.89),

("Middle East","Parthian Empire",-247,224,
 "Ctesiphon","Parthian / Persian","Arsacid kings",33.31,44.36),

("Middle East","Sasanian Empire",224,651,
 "Ctesiphon","Middle Persian","Sasanian kings",33.31,44.36),

("Middle East","Islamic Caliphates",632,1258,
 "Damascus / Baghdad","Arabic","Caliphs",33.51,36.29),

("Middle East","Ottoman Empire",1299,1922,
 "Constantinople","Ottoman Turkish / Arabic","Ottoman Sultans",41.00,28.97),

("Middle East","Modern Middle East",1922,2026,
 "Multiple","Arabic / Persian / Turkish / Hebrew",
 "Modern Governments",31.95,35.91),


# ============================================================
# AFRICA
# ============================================================

("Africa","Ancient Egypt",-3100,-30,
 "Memphis / Thebes","Egyptian Hieroglyphs","Pharaohs",29.97,31.13),

("Africa","Kingdom of Kush",-1070,350,
 "Napata / Meroe","Meroitic / Egyptian","Kushite kings",16.94,33.74),

("Africa","Carthaginian Civilization",-814,-146,
 "Carthage","Punic","Carthaginian rulers",36.85,10.33),

("Africa","Aksumite Empire",100,940,
 "Aksum","Ge'ez","Aksumite kings",14.12,38.72),

("Africa","Mali Empire",1235,1600,
 "Niani / Timbuktu","Mande Languages","Mansa Musa",14.45,-5.98),

("Africa","Songhai Empire",1464,1591,
 "Gao","Songhai / Arabic","Askia rulers",16.27,-0.04),


# ============================================================
# EAST ASIA
# ============================================================

("East Asia","Shang Dynasty",-1600,-1046,
 "Anyang","Oracle Bone Script","Shang kings",36.09,114.39),

("East Asia","Zhou Dynasty",-1046,-256,
 "Xi'an / Luoyang","Chinese Characters","Zhou kings",34.26,108.94),

("East Asia","Qin Dynasty",-221,-206,
 "Xianyang","Chinese Characters","Qin Shi Huang",34.35,108.72),

("East Asia","Han Dynasty",-206,220,
 "Chang'an","Chinese Characters","Han Emperors",34.26,108.94),

("East Asia","Tang Dynasty",618,907,
 "Chang'an","Chinese Characters","Tang Emperors",34.26,108.94),

("East Asia","Song Dynasty",960,1279,
 "Kaifeng / Hangzhou","Chinese Characters","Song Emperors",34.79,114.35),

("East Asia","Ming Dynasty",1368,1644,
 "Beijing","Chinese Characters","Ming Emperors",39.90,116.40),

("East Asia","Qing Dynasty",1644,1912,
 "Beijing","Chinese / Manchu","Qing Emperors",39.90,116.40),

("East Asia","Tokugawa Japan",1603,1868,
 "Edo","Japanese Scripts","Tokugawa Shoguns",35.68,139.69),

("East Asia","Modern East Asia",1912,2026,
 "Multiple","Chinese / Japanese / Korean",
 "Modern Governments",35.00,120.00),


# ============================================================
# SOUTHEAST ASIA
# ============================================================

("Southeast Asia","Funan",100,550,
 "Mekong region","Sanskrit / Old Khmer","Local rulers",11.50,104.90),

("Southeast Asia","Srivijaya",650,1377,
 "Palembang","Old Malay / Sanskrit","Maritime rulers",-2.99,104.77),

("Southeast Asia","Khmer Empire",802,1431,
 "Angkor","Khmer / Sanskrit","Khmer kings",13.41,103.86),

("Southeast Asia","Majapahit",1293,1527,
 "Trowulan","Old Javanese","Hayam Wuruk",-7.57,112.38),


# ============================================================
# AMERICAS
# ============================================================

("Americas","Maya Civilization",-2000,1500,
 "Multiple Maya Cities","Maya Script","Maya rulers",17.22,-89.62),

("Americas","Aztec Empire",1428,1521,
 "Tenochtitlan","Nahuatl","Moctezuma II",19.43,-99.13),

("Americas","Inca Empire",1438,1533,
 "Cusco","Quechua","Pachacuti / Atahualpa",-13.52,-71.97),


# ============================================================
# OCEANIA
# ============================================================

("Oceania","Indigenous Australian Cultures",-65000,2026,
 "Australia","Hundreds of Indigenous Languages",
 "Many Nations",-25.27,133.77),

("Oceania","Polynesian Maritime World",-1000,1800,
 "Pacific Islands","Polynesian Languages",
 "Island chiefs",-17.71,178.06)
]


# ============================================================
# LANGUAGES
# ============================================================

LANGUAGES = [

("Sanskrit","Indo-European",
 "Brahmi → Gupta → Nagari → Devanagari / Grantha","India"),

("Pali","Indo-European",
 "Brahmi and regional scripts","India"),

("Prakrit","Indo-European",
 "Brahmi and regional scripts","India"),

("Tamil","Dravidian",
 "Tamil-Brahmi → Tamil","India"),

("Telugu","Dravidian",
 "Telugu-Kannada → Telugu","India"),

("Kannada","Dravidian",
 "Kadamba / Old Kannada → Kannada","India"),

("Malayalam","Dravidian",
 "Vatteluttu / Grantha → Malayalam","India"),

("Marathi","Indo-European",
 "Modi / Devanagari","India"),

("Hindi","Indo-European",
 "Devanagari","India"),

("Bengali","Indo-European",
 "Bengali-Assamese","India"),

("Odia","Indo-European",
 "Odia","India"),

("Punjabi","Indo-European",
 "Gurmukhi / Shahmukhi","India"),

("Gujarati","Indo-European",
 "Gujarati","India"),

("Assamese","Indo-European",
 "Assamese-Bengali","India"),

("Kashmiri","Indo-European",
 "Sharada / Perso-Arabic / Devanagari","India"),

("Urdu","Indo-European",
 "Perso-Arabic / Nastaliq","India"),

("Konkani","Indo-European",
 "Devanagari / Roman / Kannada / Malayalam","India"),

("Greek","Indo-European",
 "Greek Alphabet","Europe"),

("Latin","Indo-European",
 "Latin Alphabet","Europe"),

("English","Indo-European",
 "Latin Alphabet","Europe"),

("Arabic","Afro-Asiatic",
 "Arabic Script","Middle East"),

("Persian","Indo-European",
 "Perso-Arabic","Middle East"),

("Ancient Egyptian","Afro-Asiatic",
 "Hieroglyphs / Hieratic","Africa"),

("Ge'ez","Afro-Asiatic",
 "Ge'ez Script","Africa"),

("Sumerian","Language Isolate",
 "Cuneiform","Middle East"),

("Akkadian","Semitic",
 "Cuneiform","Middle East"),

("Chinese","Sino-Tibetan",
 "Chinese Characters","East Asia"),

("Japanese","Japonic",
 "Kanji • Hiragana • Katakana","East Asia"),

("Korean","Koreanic",
 "Hangul / Hanja","East Asia"),

("Khmer","Austroasiatic",
 "Khmer Script","Southeast Asia"),

("Old Javanese","Austronesian",
 "Kawi","Southeast Asia"),

("Maya Languages","Mayan",
 "Maya Script","Americas"),

("Nahuatl","Uto-Aztecan",
 "Pictorial / Latin","Americas"),

("Quechua","Quechuan",
 "Quipu traditions / Latin","Americas"),

("Polynesian Languages","Austronesian",
 "Local traditions / Latin","Oceania")
]


# ============================================================
# ARCHAEOLOGICAL SITES
# ============================================================

SITES = [

("Mehrgarh","India",29.38,67.60,"Neolithic South Asia","Archaeological Settlement"),
("Harappa","India",30.60,72.87,"Indus Valley","Urban Archaeology"),
("Mohenjo-daro","India",27.33,68.14,"Indus Valley","Urban Archaeology"),
("Dholavira","India",23.88,70.21,"Indus Valley","Urban Archaeology"),
("Lothal","India",22.52,72.25,"Indus Valley","Ancient Port"),
("Sanchi","India",23.48,77.73,"Mauryan / Buddhist","Stupa"),
("Nalanda","India",25.13,85.44,"Gupta / Pala","University"),
("Ajanta Caves","India",20.55,75.70,"Buddhist Deccan","Rock-Cut Caves"),
("Ellora Caves","India",20.02,75.17,"Deccan","Rock-Cut Architecture"),
("Mahabalipuram","India",12.62,80.19,"Pallava","Temple Complex"),
("Brihadisvara Temple","India",10.78,79.13,"Chola","Temple"),
("Hampi","India",15.33,76.46,"Vijayanagara","Historic City"),
("Warangal Fort","India",17.96,79.59,"Kakatiya","Fort"),
("Halebidu","India",13.29,75.99,"Hoysala","Temple"),
("Konark Sun Temple","India",19.88,86.09,"Eastern Ganga","Temple"),
("Khajuraho","India",24.83,79.91,"Chandela","Temple"),
("Qutb Minar","India",28.52,77.18,"Delhi Sultanate","Monument"),
("Red Fort","India",28.65,77.24,"Mughal","Fort"),
("Taj Mahal","India",27.17,78.04,"Mughal","Monument"),
("Raigad Fort","India",18.23,73.44,"Maratha","Fort"),
("Golconda Fort","India",17.38,78.40,"Deccan","Fort"),
("Mysore Palace","India",12.30,76.65,"Mysore","Palace"),

("Pyramids of Giza","Africa",29.97,31.13,"Ancient Egypt","Monument"),
("Karnak Temple","Africa",25.72,32.65,"Ancient Egypt","Temple"),
("Meroe","Africa",16.94,33.74,"Kush","Royal City"),

("Acropolis of Athens","Europe",37.97,23.72,"Greek","Monument"),
("Colosseum","Europe",41.89,12.49,"Roman","Amphitheatre"),
("Knossos","Europe",35.29,25.16,"Minoan","Palace"),

("Persepolis","Middle East",29.93,52.89,"Persian","Palace"),
("Babylon","Middle East",32.54,44.42,"Babylonian","Ancient City"),
("Petra","Middle East",30.32,35.44,"Nabataean","Archaeological City"),

("Angkor Wat","Southeast Asia",13.41,103.86,"Khmer","Temple"),
("Forbidden City","East Asia",39.91,116.39,"Ming / Qing","Palace"),
("Machu Picchu","Americas",-13.16,-72.54,"Inca","Archaeological City")
]


# ============================================================
# HISTORICAL EVENTS
# ============================================================

EVENTS = [

(-2600,"Mature Indus Urbanism","India",27.33,68.14),
(-1900,"Transformation of Indus Cities","India",27.33,68.14),
(-1500,"Early Vedic Period","India",29.00,77.00),
(-1000,"Later Vedic Period","India",28.60,77.20),
(-600,"Rise of Mahajanapadas","India",25.61,85.14),
(-563,"Traditional Birth of Buddha","India",24.70,83.00),
(-327,"Alexander's Indian Campaigns","India",34.01,71.52),
(-322,"Rise of Mauryan Empire","India",25.61,85.14),
(-261,"Kalinga War","India",20.46,85.88),
(-185,"End of Mauryan Empire","India",25.61,85.14),
(78,"Traditional Saka Era","India",23.00,79.00),
(320,"Rise of Gupta Empire","India",25.61,85.14),
(405,"Fa-Hien Travels in India","India",25.61,85.14),
(606,"Rise of Harsha","India",27.05,79.91),
(850,"Rise of Imperial Cholas","India",10.78,79.13),
(1010,"Brihadisvara Temple Completed","India",10.78,79.13),
(1192,"Second Battle of Tarain","India",29.77,76.99),
(1206,"Delhi Sultanate Begins","India",28.61,77.20),
(1323,"Fall of Kakatiya Warangal","India",17.96,79.59),
(1336,"Foundation of Vijayanagara","India",15.33,76.46),
(1526,"First Battle of Panipat","India",29.39,76.97),
(1565,"Battle of Talikota","India",16.48,76.31),
(1632,"Construction of Taj Mahal Begins","India",27.17,78.04),
(1674,"Shivaji's Coronation","India",18.23,73.44),
(1757,"Battle of Plassey","India",23.80,88.25),
(1857,"Indian Rebellion of 1857","India",28.61,77.20),
(1947,"Indian Independence","India",28.61,77.20),
(1950,"Constitution of India","India",28.61,77.20),

(-776,"First Ancient Olympic Games","Europe",37.64,21.63),
(-490,"Battle of Marathon","Europe",38.15,23.96),
(-44,"Assassination of Julius Caesar","Europe",41.89,12.48),
(476,"Fall of Western Roman Empire","Europe",41.90,12.49),
(1453,"Fall of Constantinople","Europe",41.00,28.97),
(1492,"Columbus Reaches the Americas","Americas",28.00,-15.00),
(1789,"French Revolution","Europe",48.85,2.35),
(1914,"First World War","Europe",50.00,10.00),
(1939,"Second World War Begins","Europe",52.23,21.01),
(1969,"Moon Landing","Americas",28.57,-80.65)
]


# ============================================================
# DATABASE
# ============================================================

def connect():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    return c


def initialize_database():

    c = connect()
    x = c.cursor()

    x.executescript("""
    DROP TABLE IF EXISTS civilizations;
    DROP TABLE IF EXISTS languages;
    DROP TABLE IF EXISTS sites;
    DROP TABLE IF EXISTS events;

    CREATE TABLE civilizations(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        region TEXT,
        name TEXT,
        start_year INTEGER,
        end_year INTEGER,
        capital TEXT,
        language TEXT,
        ruler TEXT,
        lat REAL,
        lon REAL
    );

    CREATE TABLE languages(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        language TEXT,
        family TEXT,
        script TEXT,
        region TEXT
    );

    CREATE TABLE sites(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        region TEXT,
        lat REAL,
        lon REAL,
        civilization TEXT,
        type TEXT
    );

    CREATE TABLE events(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        year INTEGER,
        name TEXT,
        region TEXT,
        lat REAL,
        lon REAL
    );
    """)

    x.executemany(
        """
        INSERT INTO civilizations
        (region,name,start_year,end_year,capital,language,ruler,lat,lon)
        VALUES(?,?,?,?,?,?,?,?,?)
        """,
        CIVILIZATIONS
    )

    x.executemany(
        """
        INSERT INTO languages
        (language,family,script,region)
        VALUES(?,?,?,?)
        """,
        LANGUAGES
    )

    x.executemany(
        """
        INSERT INTO sites
        (name,region,lat,lon,civilization,type)
        VALUES(?,?,?,?,?,?)
        """,
        SITES
    )

    x.executemany(
        """
        INSERT INTO events
        (year,name,region,lat,lon)
        VALUES(?,?,?,?,?)
        """,
        EVENTS
    )

    c.commit()
    c.close()


# ============================================================
# API
# ============================================================

@app.route("/api/stats")
def stats():

    c = connect()

    result = {}

    for table in ["civilizations","languages","sites","events"]:
        result[table] = c.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

    c.close()

    return jsonify(result)


@app.route("/api/civilizations")
def civilizations():

    year = request.args.get("year",2026,type=int)
    region = request.args.get("region","World")

    c = connect()

    if region == "World":
        rows = c.execute("""
            SELECT *
            FROM civilizations
            WHERE start_year <= ?
            AND end_year >= ?
            ORDER BY
                CASE WHEN region='India' THEN 0 ELSE 1 END,
                start_year
        """,(year,year)).fetchall()

    else:

        rows = c.execute("""
            SELECT *
            FROM civilizations
            WHERE region=?
            AND start_year <= ?
            AND end_year >= ?
            ORDER BY start_year
        """,(region,year,year)).fetchall()

    c.close()

    return jsonify([dict(r) for r in rows])


@app.route("/api/all_civilizations")
def all_civilizations():

    region = request.args.get("region","World")

    c = connect()

    if region == "World":
        rows = c.execute("""
            SELECT *
            FROM civilizations
            ORDER BY
            CASE WHEN region='India' THEN 0 ELSE 1 END,
            start_year
        """).fetchall()

    else:
        rows = c.execute("""
            SELECT *
            FROM civilizations
            WHERE region=?
            ORDER BY start_year
        """,(region,)).fetchall()

    c.close()

    return jsonify([dict(r) for r in rows])


@app.route("/api/languages")
def languages():

    region = request.args.get("region","World")

    c = connect()

    if region == "World":
        rows = c.execute("""
            SELECT *
            FROM languages
            ORDER BY
            CASE WHEN region='India' THEN 0 ELSE 1 END,
            language
        """).fetchall()

    else:
        rows = c.execute("""
            SELECT *
            FROM languages
            WHERE region=?
            ORDER BY language
        """,(region,)).fetchall()

    c.close()

    return jsonify([dict(r) for r in rows])


@app.route("/api/sites")
def sites():

    region = request.args.get("region","World")

    c = connect()

    if region == "World":
        rows = c.execute("""
            SELECT *
            FROM sites
            ORDER BY
            CASE WHEN region='India' THEN 0 ELSE 1 END,
            name
        """).fetchall()

    else:
        rows = c.execute("""
            SELECT *
            FROM sites
            WHERE region=?
            ORDER BY name
        """,(region,)).fetchall()

    c.close()

    return jsonify([dict(r) for r in rows])


@app.route("/api/events")
def events():

    region = request.args.get("region","World")

    c = connect()

    if region == "World":
        rows = c.execute("""
            SELECT *
            FROM events
            ORDER BY year
        """).fetchall()

    else:
        rows = c.execute("""
            SELECT *
            FROM events
            WHERE region=?
            ORDER BY year
        """,(region,)).fetchall()

    c.close()

    return jsonify([dict(r) for r in rows])


@app.route("/api/search")
def search():

    q = request.args.get("q","").strip()

    if not q:
        return jsonify([])

    p = f"%{q}%"

    c = connect()

    results = []

    rows = c.execute("""
        SELECT name,region,'Civilization' AS category,
        language,capital,ruler
        FROM civilizations
        WHERE name LIKE ?
        OR region LIKE ?
        OR language LIKE ?
        OR capital LIKE ?
        LIMIT 50
    """,(p,p,p,p)).fetchall()

    results.extend([dict(r) for r in rows])

    rows = c.execute("""
        SELECT language AS name,region,
        'Language / Script' AS category,
        family,script
        FROM languages
        WHERE language LIKE ?
        OR family LIKE ?
        OR script LIKE ?
        LIMIT 50
    """,(p,p,p)).fetchall()

    results.extend([dict(r) for r in rows])

    rows = c.execute("""
        SELECT name,region,
        'Archaeology' AS category,
        civilization,type
        FROM sites
        WHERE name LIKE ?
        OR region LIKE ?
        OR civilization LIKE ?
        LIMIT 50
    """,(p,p,p)).fetchall()

    results.extend([dict(r) for r in rows])

    c.close()

    return jsonify(results)


# ============================================================
# FRONTEND
# ============================================================

HTML = r"""
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<meta name="viewport"
content="width=device-width,initial-scale=1">

<title>CHRONOS — Global Historical Atlas</title>

<link rel="preconnect"
href="https://fonts.googleapis.com">

<link href=
"https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700&family=Inter:wght@300;400;500;600;700&display=swap"
rel="stylesheet">

<link rel="stylesheet"
href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">

<script src=
"https://unpkg.com/leaflet@1.9.4/dist/leaflet.js">
</script>

<style>

*{
box-sizing:border-box
}

:root{
--gold:#d8ae58;
--gold2:#f1d18b;
--bg:#030405;
--panel:#080a0e;
--line:rgba(255,255,255,.08);
--muted:#666
}

html{
scroll-behavior:smooth
}

body{
margin:0;
background:
radial-gradient(
circle at 50% -20%,
rgba(216,174,88,.16),
transparent 45%
),
#030405;
color:#eee;
font-family:Inter,sans-serif
}

nav{
height:70px;
position:sticky;
top:0;
z-index:9999;
display:flex;
align-items:center;
justify-content:space-between;
padding:0 4%;
background:rgba(3,4,5,.94);
backdrop-filter:blur(20px);
border-bottom:1px solid var(--line)
}

.logo{
font:25px Cinzel;
letter-spacing:7px;
color:var(--gold2)
}

.nav button{
background:none;
border:0;
color:#777;
font-size:9px;
letter-spacing:2px;
cursor:pointer;
margin-left:17px
}

.nav button:hover{
color:white
}

.hero{
min-height:720px;
padding:110px 6%;
display:flex;
align-items:center
}

.eyebrow{
font-size:9px;
letter-spacing:5px;
color:var(--gold);
margin-bottom:20px
}

h1{
font:clamp(58px,9vw,125px) Cinzel;
line-height:.88;
margin:0;
font-weight:400
}

h1 span{
color:var(--gold)
}

.hero p{
max-width:900px;
color:#777;
line-height:1.9;
font-size:13px;
margin-top:35px
}

.stats{
display:flex;
gap:45px;
margin-top:45px;
flex-wrap:wrap
}

.stat strong{
font:38px Cinzel;
color:var(--gold2);
display:block
}

.stat small{
font-size:8px;
letter-spacing:2px;
color:#555
}

section{
padding:85px 4%;
scroll-margin-top:80px
}

h2{
font:42px Cinzel;
font-weight:400;
margin:0 0 10px
}

.subtitle{
color:#666;
font-size:10px;
margin-bottom:30px
}

#map{
height:620px;
border:1px solid var(--line);
background:#050609
}

.leaflet-tile{
filter:
brightness(.35)
saturate(.35)
contrast(1.2)
}

.leaflet-popup-content-wrapper,
.leaflet-popup-tip{
background:#090b0f;
color:white
}

.gates{
display:grid;
grid-template-columns:
repeat(4,1fr);
gap:12px;
margin-top:18px
}

.gate{
min-height:160px;
padding:25px;
background:
linear-gradient(145deg,#0e1116,#060709);
border:1px solid var(--line);
cursor:pointer;
transition:.3s
}

.gate:hover,
.gate.active{
transform:translateY(-5px);
border-color:rgba(216,174,88,.6);
box-shadow:
0 20px 60px rgba(0,0,0,.55)
}

.gate.india{
border-color:
rgba(216,174,88,.5);
background:
linear-gradient(
145deg,
rgba(216,174,88,.14),
#07090c
)
}

.gate b{
display:block;
font:22px Cinzel;
color:var(--gold2);
margin-bottom:10px
}

.gate span{
color:#666;
font-size:9px;
line-height:1.7
}

.timeline{
padding:40px;
background:
rgba(255,255,255,.025);
border:1px solid var(--line)
}

.year{
font:65px Cinzel;
color:var(--gold2)
}

.period{
font-size:9px;
letter-spacing:4px;
color:#555
}

input[type=range]{
width:100%;
margin:40px 0;
accent-color:var(--gold)
}

.timeline-scale{
display:flex;
justify-content:space-between;
color:#444;
font-size:8px;
letter-spacing:1px
}

.grid{
display:grid;
grid-template-columns:
repeat(auto-fit,minmax(280px,1fr));
gap:15px
}

.card{
padding:25px;
background:
rgba(255,255,255,.025);
border:1px solid var(--line);
cursor:pointer;
transition:.3s
}

.card:hover{
transform:translateY(-5px);
border-color:
rgba(216,174,88,.55)
}

.card small{
color:var(--gold);
font-size:8px;
letter-spacing:2px
}

.card h3{
font:22px Cinzel;
font-weight:400
}

.card p{
font-size:10px;
line-height:1.8;
color:#777
}

.meta{
display:grid;
grid-template-columns:1fr 1fr;
gap:7px
}

.meta div{
padding:10px;
background:rgba(255,255,255,.035)
}

.meta small{
display:block;
color:#444;
margin-bottom:5px
}

.meta strong{
font-size:9px
}

.language-grid{
display:grid;
grid-template-columns:
repeat(auto-fit,minmax(270px,1fr));
gap:10px
}

.language{
padding:22px;
background:
rgba(255,255,255,.025);
border:1px solid var(--line);
cursor:pointer;
transition:.3s
}

.language:hover{
transform:translateY(-4px);
border-color:
rgba(216,174,88,.5)
}

.language b{
font:20px Cinzel;
color:var(--gold2)
}

.language span{
display:block;
font-size:9px;
color:#666;
margin-top:8px;
line-height:1.5
}

.site{
padding:23px;
background:
rgba(255,255,255,.025);
border:1px solid var(--line);
cursor:pointer;
transition:.3s
}

.site:hover{
transform:translateY(-5px);
border-color:
rgba(216,174,88,.5)
}

.site h3{
font:20px Cinzel;
font-weight:400
}

.site p{
font-size:9px;
line-height:1.8;
color:#666
}

.events{
display:grid;
gap:10px
}

.event{
padding:20px;
display:grid;
grid-template-columns:110px 1fr;
background:
rgba(255,255,255,.025);
border:1px solid var(--line)
}

.event-year{
font:19px Cinzel;
color:var(--gold)
}

.event h3{
font:18px Cinzel;
margin:0 0 6px
}

.event p{
font-size:9px;
color:#666
}

.compare{
display:grid;
grid-template-columns:1fr 1fr;
gap:1px;
background:var(--line)
}

.compare>div{
background:#080a0e;
padding:35px
}

.compare h3{
font:24px Cinzel;
color:var(--gold2)
}

.compare-item{
padding:16px 0;
border-bottom:1px solid var(--line)
}

.compare-item small{
display:block;
font-size:8px;
letter-spacing:2px;
color:#444;
margin-bottom:7px
}

.compare-item span{
font-size:10px;
color:#888;
line-height:1.7
}

#detail{
position:fixed;
right:20px;
bottom:20px;
width:440px;
max-height:80vh;
overflow:auto;
z-index:10000;
padding:30px;
background:#080a0e;
border:1px solid var(--line);
box-shadow:0 30px 100px #000;
transform:translateX(120%);
transition:.4s
}

#detail.open{
transform:translateX(0)
}

.close{
position:absolute;
right:12px;
top:12px;
width:30px;
height:30px;
border-radius:50%;
background:#111;
border:1px solid #333;
color:white;
cursor:pointer
}

#detail h2{
font-size:29px
}

.detail{
display:grid;
grid-template-columns:1fr 1fr;
gap:8px
}

.detail div{
padding:12px;
background:
rgba(255,255,255,.04)
}

.detail small{
display:block;
font-size:8px;
color:#444;
margin-bottom:5px
}

.detail strong{
font-size:9px
}

.search{
position:fixed;
inset:0;
z-index:20000;
background:
rgba(0,0,0,.92);
display:none;
justify-content:center;
align-items:flex-start;
padding-top:100px
}

.search.open{
display:flex
}

.search-inner{
width:min(800px,90%);
padding:30px;
background:#090b0f;
border:1px solid var(--line)
}

.search-inner input{
width:100%;
padding:15px 0;
background:none;
border:0;
border-bottom:1px solid #333;
outline:0;
color:white;
font:23px Cinzel
}

.result{
padding:17px;
border-bottom:1px solid var(--line);
cursor:pointer
}

.result:hover{
background:#111
}

.result small{
font-size:8px;
letter-spacing:2px;
color:var(--gold)
}

.result b{
display:block;
font:18px Cinzel;
margin:6px 0
}

.result span{
font-size:9px;
color:#666
}

footer{
padding:80px 5%;
border-top:1px solid var(--line);
text-align:center;
color:#555;
font-size:9px;
line-height:2
}

@media(max-width:950px){

.gates{
grid-template-columns:
repeat(2,1fr)
}

.nav button{
margin-left:5px
}

}

@media(max-width:600px){

.gates{
grid-template-columns:1fr
}

.compare{
grid-template-columns:1fr
}

#detail{
width:calc(100% - 30px);
right:15px
}

.hero{
min-height:600px
}

}

</style>

</head>

<body>

<nav>

<div class="logo">CHRONOS.</div>

<div class="nav">

<button onclick="scrollToId('world')">
WORLD
</button>

<button onclick="scrollToId('timeline')">
TIME
</button>

<button onclick="scrollToId('civilizations')">
CIVILIZATIONS
</button>

<button onclick="scrollToId('languages')">
LANGUAGES
</button>

<button onclick="scrollToId('archaeology')">
ARCHAEOLOGY
</button>

<button onclick="openSearch()">
SEARCH
</button>

</div>

</nav>


<section class="hero">

<div>

<div class="eyebrow">
DIGITAL HUMANITIES • TEMPORAL DATA • GLOBAL HISTORY
</div>

<h1>
THE WORLD
<br>
<span>THROUGH TIME.</span>
</h1>

<p>
A temporal atlas of civilizations, languages,
scripts, political systems, archaeological sites
and historical events — from the earliest settlements
to the contemporary world.
</p>

<div class="stats">

<div class="stat">
<strong id="statC">—</strong>
<small>CIVILIZATIONS</small>
</div>

<div class="stat">
<strong id="statL">—</strong>
<small>LANGUAGES</small>
</div>

<div class="stat">
<strong id="statS">—</strong>
<small>ARCHAEOLOGICAL SITES</small>
</div>

<div class="stat">
<strong id="statE">—</strong>
<small>HISTORICAL EVENTS</small>
</div>

</div>

</div>

</section>


<section id="world">

<div class="eyebrow">
01 • GLOBAL GATEWAY
</div>

<h2 id="regionTitle">
THE WORLD
</h2>

<div class="subtitle"
id="regionDescription">
Explore the complete human story.
</div>

<div id="map"></div>

<div class="gates">

<div class="gate india"
onclick="selectRegion('India')">

<b>🇮🇳 INDIA ★★★★★</b>

<span>
Indus Valley → Vedic → Mahajanapadas →
Maurya → Gupta → Chola → Kakatiya →
Vijayanagara → Mughal → Maratha → Modern India
</span>

</div>


<div class="gate"
onclick="selectRegion('Europe')">

<b>🇪🇺 EUROPE</b>

<span>
Minoan → Greek → Roman → Byzantine →
Medieval → Renaissance → Modern
</span>

</div>


<div class="gate"
onclick="selectRegion('Middle East')">

<b>🏺 MIDDLE EAST</b>

<span>
Sumer → Akkad → Babylon → Assyria →
Persia → Caliphates → Ottoman
</span>

</div>


<div class="gate"
onclick="selectRegion('East Asia')">

<b>🏯 EAST ASIA</b>

<span>
Shang → Zhou → Qin → Han → Tang →
Song → Ming → Qing → Japan
</span>

</div>


<div class="gate"
onclick="selectRegion('Southeast Asia')">

<b>🌏 SOUTHEAST ASIA</b>

<span>
Funan → Srivijaya → Khmer → Majapahit
</span>

</div>


<div class="gate"
onclick="selectRegion('Africa')">

<b>🌍 AFRICA</b>

<span>
Egypt → Kush → Carthage → Aksum →
Mali → Songhai
</span>

</div>


<div class="gate"
onclick="selectRegion('Americas')">

<b>🌎 AMERICAS</b>

<span>
Maya → Aztec → Inca → Modern Americas
</span>

</div>


<div class="gate"
onclick="selectRegion('Oceania')">

<b>🌊 OCEANIA</b>

<span>
Indigenous Australia → Pacific maritime
worlds → Modern Oceania
</span>

</div>

</div>

</section>


<section id="timeline">

<div class="eyebrow">
02 • CHRONOS TIME MACHINE
</div>

<h2>
TRAVEL THROUGH TIME
</h2>

<div class="timeline">

<div class="year"
id="yearDisplay">
2026 CE
</div>

<div class="period"
id="periodDisplay">
CONTEMPORARY WORLD
</div>

<input
id="timelineSlider"
type="range"
min="-7000"
max="2026"
value="2026"
step="1"
>

<div class="timeline-scale">

<span>7000 BCE</span>

<span>5000 BCE</span>

<span>3000 BCE</span>

<span>1000 BCE</span>

<span>1 CE</span>

<span>1000 CE</span>

<span>1500 CE</span>

<span>2026</span>

</div>

</div>

</section>


<section id="civilizations">

<div class="eyebrow">
03 • POLITICAL WORLDS
</div>

<h2 id="civilizationHeading">
WORLD CIVILIZATIONS
</h2>

<div class="subtitle">
Civilizations active at the selected point in history.
</div>

<div class="grid"
id="civilizationGrid">
</div>

</section>


<section id="languages">

<div class="eyebrow">
04 • LANGUAGE & SCRIPT
</div>

<h2 id="languageHeading">
VOICES OF CIVILIZATION
</h2>

<div class="subtitle">
Languages reveal continuity, migration,
identity and cultural transformation.
</div>

<div class="language-grid"
id="languageGrid">
</div>

</section>


<section id="archaeology">

<div class="eyebrow">
05 • ARCHAEOLOGY
</div>

<h2>
SITES THAT SURVIVED TIME
</h2>

<div class="subtitle">
Cities, temples, monuments and archaeological landscapes.
</div>

<div class="grid"
id="siteGrid">
</div>

</section>


<section>

<div class="eyebrow">
06 • HISTORY IN MOTION
</div>

<h2>
EVENTS THAT CHANGED HISTORY
</h2>

<div class="events"
id="eventGrid">
</div>

</section>


<section>

<div class="eyebrow">
07 • THEN ↔ NOW
</div>

<h2>
HISTORY COMPARED WITH THE PRESENT
</h2>

<div class="compare">

<div>

<h3 id="thenTitle">
THEN
</h3>

<div id="thenContent">
Select a civilization.
</div>

</div>

<div>

<h3>
NOW • 2026
</h3>

<div class="compare-item">

<small>
POLITICAL SYSTEM
</small>

<span id="nowPolitical">
Modern states
</span>

</div>

<div class="compare-item">

<small>
LANGUAGES
</small>

<span id="nowLanguage">
Multiple languages
</span>

</div>

<div class="compare-item">

<small>
SCRIPTS
</small>

<span id="nowScript">
Multiple scripts
</span>

</div>

<div class="compare-item">

<small>
SOCIETY
</small>

<span id="nowSociety">
Modern societies
</span>

</div>

</div>

</div>

</section>


<div id="detailPanel">

<button
class="close"
onclick="closeDetail()">
×
</button>

<div class="eyebrow"
id="detailType">
CHRONOS
</div>

<h2 id="detailTitle">
</h2>

<div
id="detailGrid"
class="detail">
</div>

</div>


<div
class="search"
id="searchPanel"
onclick="closeSearch(event)">

<div
class="search-inner"
onclick="event.stopPropagation()">

<input
id="searchInput"
placeholder="Search Sanskrit, Chola, pyramids, Rome..."
autocomplete="off"
>

<div id="searchResults">
</div>

</div>

</div>


<footer>

<div
style="
font:26px Cinzel;
letter-spacing:8px;
color:#d8ae58;
margin-bottom:10px
">
CHRONOS
</div>

GLOBAL HISTORICAL ATLAS

<br>

TEMPORAL • CULTURAL • POLITICAL • ARCHAEOLOGICAL

<br><br>

Python • Flask • SQLite • JavaScript • Leaflet

</footer>


<script>

let map;

let currentRegion="World";

let currentYear=2026;

let mapMarkers=[];


const regionDescriptions={

"World":
"Explore civilizations across every inhabited region of the planet.",

"India":
"An exceptionally deep timeline spanning prehistoric South Asia, the Indus cities, Vedic traditions, ancient kingdoms, medieval empires and modern India.",

"Europe":
"From the Bronze Age Aegean and Classical Greece to Rome, Byzantium, Renaissance Europe and the modern era.",

"Middle East":
"From Mesopotamian cities and ancient Persia to Islamic caliphates, the Ottoman world and modern states.",

"East Asia":
"China, Japan and Korea across thousands of years of dynastic and cultural transformation.",

"Southeast Asia":
"Mainland and maritime civilizations connecting India, China and the wider Pacific world.",

"Africa":
"Ancient Egypt, Kush, Carthage, Aksum and powerful West African empires.",

"Americas":
"Ancient Maya, Aztec and Inca civilizations and the modern Americas.",

"Oceania":
"Deep Indigenous histories and the maritime cultures of the Pacific."
};


const presentData={

"World":[
"Multiple modern sovereign states",
"Hundreds of languages",
"Latin, Cyrillic, Greek, Indic, Arabic and many other scripts",
"Extremely diverse societies"
],

"India":[
"Federal parliamentary republic",
"Hindi, English and dozens of regional languages",
"Devanagari, Telugu, Tamil, Kannada, Malayalam, Bengali, Gujarati, Gurmukhi, Odia and Perso-Arabic scripts",
"Multilingual and multicultural society"
],

"Europe":[
"Multiple sovereign states",
"Romance, Germanic, Slavic, Hellenic and other languages",
"Latin, Cyrillic and Greek scripts",
"Highly interconnected societies"
],

"Middle East":[
"Multiple modern states",
"Arabic, Persian, Turkish, Hebrew and others",
"Arabic, Hebrew and Latin scripts",
"Highly diverse societies"
],

"East Asia":[
"Multiple modern states",
"Chinese, Japanese, Korean and others",
"Chinese characters, Japanese scripts and Hangul",
"Highly urbanized societies"
],

"Southeast Asia":[
"Multiple modern states",
"Austronesian, Austroasiatic, Tai-Kadai and others",
"Latin and Indic-derived scripts",
"Highly diverse societies"
],

"Africa":[
"Multiple modern states",
"Hundreds of languages",
"Latin, Arabic, Ethiopic and local scripts",
"Extremely diverse societies"
],

"Americas":[
"Multiple modern states",
"English, Spanish, Portuguese and Indigenous languages",
"Primarily Latin plus Indigenous traditions",
"Highly diverse societies"
],

"Oceania":[
"Multiple states and territories",
"English and Indigenous/Pacific languages",
"Latin and local traditions",
"Indigenous and modern societies"
]

};


function formatYear(year){

if(year < 0){

return Math.abs(year)+" BCE";

}

if(year === 0){

return "1 BCE";

}

return year+" CE";

}


function historicalPeriod(year){

if(year <= -5000)
return "NEOLITHIC WORLD";

if(year <= -3000)
return "EARLY CIVILIZATIONS";

if(year <= -1500)
return "BRONZE AGE";

if(year <= -600)
return "IRON AGE / EARLY KINGDOMS";

if(year <= 300)
return "CLASSICAL ANTIQUITY";

if(year <= 700)
return "LATE ANTIQUITY";

if(year <= 1200)
return "EARLY MEDIEVAL WORLD";

if(year <= 1500)
return "MEDIEVAL WORLD";

if(year <= 1800)
return "EARLY MODERN WORLD";

if(year <= 1914)
return "INDUSTRIAL WORLD";

if(year <= 1945)
return "WORLD WAR ERA";

return "CONTEMPORARY WORLD";

}


function scrollToId(id){

document.getElementById(id)
.scrollIntoView({
behavior:"smooth"
});

}


function initializeMap(){

map = L.map("map")
.setView([25,20],2);

L.tileLayer(
"https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
{
attribution:"© OpenStreetMap"
}
).addTo(map);

}


function selectRegion(region){

currentRegion=region;

document.getElementById(
"regionTitle"
).textContent =
region.toUpperCase();

document.getElementById(
"regionDescription"
).textContent =
regionDescriptions[region];

if(region==="India"){

map.flyTo(
[22.5,79],
5,
{duration:1.2}
);

}

else if(region==="Europe"){

map.flyTo(
[50,15],
4,
{duration:1.2}
);

}

else if(region==="Middle East"){

map.flyTo(
[30,44],
4,
{duration:1.2}
);

}

else if(region==="East Asia"){

map.flyTo(
[35,110],
4,
{duration:1.2}
);

}

else if(region==="Africa"){

map.flyTo(
[5,20],
3.5,
{duration:1.2}
);

}

else if(region==="Americas"){

map.flyTo(
[10,-75],
3,
{duration:1.2}
);

}

else if(region==="Southeast Asia"){

map.flyTo(
[8,110],
4,
{duration:1.2}
);

}

else if(region==="Oceania"){

map.flyTo(
[-20,135],
3,
{duration:1.2}
);

}

else{

map.flyTo(
[25,20],
2,
{duration:1.2}
);

}

document
.querySelectorAll(".gate")
.forEach(g=>g.classList.remove("active"));

loadEverything();

}


async function loadEverything(){

currentYear =
parseInt(
document.getElementById(
"timelineSlider"
).value
);

document.getElementById(
"yearDisplay"
).textContent =
formatYear(currentYear);

document.getElementById(
"periodDisplay"
).textContent =
historicalPeriod(currentYear);

await loadCivilizations();

await loadLanguages();

await loadSites();

await loadEvents();

await updateMap();

updatePresent();

}


async function loadCivilizations(){

let url =
"/api/civilizations?year="+
currentYear;

if(currentRegion!=="World"){

url +=
"&region="+
encodeURIComponent(currentRegion);

}

let data =
await fetch(url)
.then(r=>r.json());

let grid =
document.getElementById(
"civilizationGrid"
);

grid.innerHTML="";

document.getElementById(
"civilizationHeading"
).textContent =
currentRegion==="World"
?
"WORLD CIVILIZATIONS"
:
currentRegion.toUpperCase()
+
" • CIVILIZATIONS";


if(data.length===0){

grid.innerHTML=`
<div class="card">

<small>
NO RECORDED POLITY
</small>

<h3>
No record at this date
</h3>

<p>
Move the timeline to another historical period.
</p>

</div>
`;

return;

}


data.forEach(c=>{

let card =
document.createElement("div");

card.className="card";

card.innerHTML=`

<small>
${c.region.toUpperCase()}
</small>

<h3>
${c.name}
</h3>

<p>
${formatYear(c.start_year)}
—
${formatYear(c.end_year)}
</p>

<div class="meta">

<div>
<small>
CAPITAL
</small>
<strong>
${c.capital}
</strong>
</div>

<div>
<small>
LANGUAGE
</small>
<strong>
${c.language}
</strong>
</div>

<div>
<small>
LEADERSHIP
</small>
<strong>
${c.ruler}
</strong>
</div>

<div>
<small>
LOCATION
</small>
<strong>
${c.lat.toFixed(2)},
${c.lon.toFixed(2)}
</strong>
</div>

</div>
`;

card.onclick=()=>{

showDetail(
"HISTORICAL POLITY",
c.name,
[
["REGION",c.region],
["PERIOD",
formatYear(c.start_year)+
" — "+
formatYear(c.end_year)],
["CAPITAL",c.capital],
["LANGUAGE",c.language],
["LEADERSHIP",c.ruler]
]
);

};

grid.appendChild(card);

});

}


async function loadLanguages(){

let url =
"/api/languages?region="+
encodeURIComponent(currentRegion);

let data =
await fetch(url)
.then(r=>r.json());

let grid =
document.getElementById(
"languageGrid"
);

grid.innerHTML="";

document.getElementById(
"languageHeading"
).textContent =
currentRegion==="World"
?
"VOICES OF THE WORLD"
:
currentRegion.toUpperCase()
+
" • LANGUAGES & SCRIPTS";


data.forEach(l=>{

let card =
document.createElement("div");

card.className="language";

card.innerHTML=`

<b>
${l.language}
</b>

<span>
Family: ${l.family}
</span>

<span>
Script: ${l.script}
</span>

<span>
Region: ${l.region}
</span>

`;

card.onclick=()=>{

showDetail(
"LANGUAGE & SCRIPT",
l.language,
[
["FAMILY",l.family],
["SCRIPT",l.script],
["REGION",l.region]
]
);

};

grid.appendChild(card);

});

}


async function loadSites(){

let url =
"/api/sites?region="+
encodeURIComponent(currentRegion);

let data =
await fetch(url)
.then(r=>r.json());

let grid =
document.getElementById(
"siteGrid"
);

grid.innerHTML="";

data.forEach(s=>{

let card =
document.createElement("div");

card.className="site";

card.innerHTML=`

<h3>
${s.name}
</h3>

<p>

${s.region}

<br>

${s.civilization}

<br>

${s.type}

<br>

${s.lat},
${s.lon}

</p>
`;

card.onclick=()=>{

showDetail(
"ARCHAEOLOGICAL SITE",
s.name,
[
["REGION",s.region],
["CIVILIZATION",s.civilization],
["TYPE",s.type],
["COORDINATES",
s.lat+", "+s.lon]
]
);

};

grid.appendChild(card);

});

}


async function loadEvents(){

let url =
"/api/events?region="+
encodeURIComponent(currentRegion);

let data =
await fetch(url)
.then(r=>r.json());

let grid =
document.getElementById(
"eventGrid"
);

grid.innerHTML="";

data.forEach(e=>{

let item =
document.createElement("div");

item.className="event";

item.innerHTML=`

<div class="event-year">
${formatYear(e.year)}
</div>

<div>

<h3>
${e.name}
</h3>

<p>
${e.region}
</p>

</div>
`;

grid.appendChild(item);

});

}


async function updateMap(){

mapMarkers.forEach(
m=>map.removeLayer(m)
);

mapMarkers=[];

let url =
"/api/civilizations?year="+
currentYear;

if(currentRegion!=="World"){

url +=
"&region="+
encodeURIComponent(currentRegion);

}

let data =
await fetch(url)
.then(r=>r.json());


data.forEach(c=>{

let marker =
L.circleMarker(
[c.lat,c.lon],
{
radius:
currentRegion==="India"
?11
:8,

color:"#d8ae58",

fillColor:"#d8ae58",

fillOpacity:.78,

weight:2
}
).addTo(map);


marker.bindPopup(`

<div style="
font-family:Inter;
min-width:180px
">

<div style="
font-family:Cinzel;
font-size:18px;
margin-bottom:8px
">

${c.name}

</div>

<div style="
font-size:9px;
color:#888;
line-height:1.8
">

${formatYear(c.start_year)}
—
${formatYear(c.end_year)}

<br>

Language:
${c.language}

<br>

Capital:
${c.capital}

</div>

</div>

`);

mapMarkers.push(marker);

});

}


function updatePresent(){

let p =
presentData[currentRegion];

document.getElementById(
"nowPolitical"
).textContent=p[0];

document.getElementById(
"nowLanguage"
).textContent=p[1];

document.getElementById(
"nowScript"
).textContent=p[2];

document.getElementById(
"nowSociety"
).textContent=p[3];

}


function showDetail(
type,
title,
fields
){

document.getElementById(
"detailType"
).textContent=type;

document.getElementById(
"detailTitle"
).textContent=title;

let grid =
document.getElementById(
"detailGrid"
);

grid.innerHTML="";

fields.forEach(f=>{

grid.innerHTML += `

<div>

<small>
${f[0]}
</small>

<strong>
${f[1]}
</strong>

</div>

`;

});


document.getElementById(
"detailPanel"
).classList.add("open");


document.getElementById(
"thenTitle"
).textContent =
"THEN • "+title;


document.getElementById(
"thenContent"
).innerHTML =
fields.map(
f=>`

<div class="compare-item">

<small>
${f[0]}
</small>

<span>
${f[1]}
</span>

</div>

`
).join("");

}


function closeDetail(){

document.getElementById(
"detailPanel"
).classList.remove("open");

}


function openSearch(){

document.getElementById(
"searchPanel"
).classList.add("open");

document.getElementById(
"searchInput"
).focus();

}


function closeSearch(event){

if(
event.target.id==="searchPanel"
){

document.getElementById(
"searchPanel"
).classList.remove("open");

}

}


async function updateStats(){

let s =
await fetch(
"/api/stats"
).then(r=>r.json());

document.getElementById(
"statC"
).textContent =
s.civilizations;

document.getElementById(
"statL"
).textContent =
s.languages;

document.getElementById(
"statS"
).textContent =
s.sites;

document.getElementById(
"statE"
).textContent =
s.events;

}


document.getElementById(
"timelineSlider"
).addEventListener(
"input",
loadEverything
);


document.getElementById(
"searchInput"
).addEventListener(
"input",
async function(){

let q =
this.value.trim();

let output =
document.getElementById(
"searchResults"
);

if(!q){

output.innerHTML="";

return;

}

let results =
await fetch(
"/api/search?q="+
encodeURIComponent(q)
).then(r=>r.json());


output.innerHTML =
results.map(x=>`

<div class="result">

<small>
${x.category}
</small>

<b>
${x.name}
</b>

<span>
${x.region || ""}
${x.script ? " • "+x.script : ""}
</span>

</div>

`).join("");

}
);


async function start(){

initializeMap();

await updateStats();

await selectRegion("World");

}


start();

</script>

</body>

</html>
"""


@app.route("/")
def home():
    return render_template_string(HTML)


# ============================================================
# START
# ============================================================

if __name__ == "__main__":

    initialize_database()

    print()
    print("=" * 75)
    print("                         CHRONOS 3.0")
    print("                  GLOBAL HISTORICAL ATLAS")
    print("=" * 75)
    print()
    print("Database:")
    print("SQLite / chronos.db")
    print()
    print("Deepest Indian timeline:")
    print("7000 BCE → 2026 CE")
    print()
    print("Civilizations:",len(CIVILIZATIONS))
    print("Languages:",len(LANGUAGES))
    print("Archaeological sites:",len(SITES))
    print("Historical events:",len(EVENTS))
    print()
    print("Open:")
    print("http://127.0.0.1:5000")
    print()
    print("=" * 75)

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )