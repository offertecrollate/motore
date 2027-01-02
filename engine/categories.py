"""
Categorie di prodotto (per i filtri del sito), ricavate dal nome e dalla
categoria del negozio con parole chiave in italiano, tedesco, francese e inglese.
"""
import re

CATEGORIES = [
    # id, nomi (it, de, fr), espressioni cercate all'INIZIO di una parola (niente più "tv" o "pc" dentro altre parole)
    ("smartphone", {"it": "Smartphone e tablet", "de": "Smartphones und Tablets", "fr": "Smartphones et tablettes"},
     r"smartphone|iphone|ipad|galaxy|sgs\d|sgw\d|samsung (?:sm-|ef-|gp-|clear|silicone|misty|fabric|anti-refl|carbon|outdoor|standing)|"
     r"pixel \d|handy|telefon|cellular|téléphone|tablet|kindle|e-reader|"
     r"smart ?watch|apple watch|watch ?(?:\d|ultra|band|case)|cinturin\w+.{0,40}(?:watch|band|garmin|xiaomi)|fascia da braccio|sport band|magsafe|magnet case|power ?bank|powerbank|"
     r"caricator|caricabatteri\w+.{0,40}(?:usb|gan|iphone|telefon|rapid|wireless|cellul)|ladegerät|chargeur|ricarica (?:rapida|wireless)|cavo (?:dati|usb|di ricarica|magnetico)|"
     r"cavo.{0,30}(?:type-?c|tipo ?-?c|lightning|usb)|usb-?c? kabel|ladekabel|adattatore.{0,30}(?:usb|type-?c|tipo ?-?c)|screen protector|"
     r"pellicola.{0,25}(?:schermo|display|protettiva)|vetro temperato|bastone.{0,6}selfie|selfie|custodi\w+.{0,30}(?:iphone|samsung|telefon|apple|magsafe|pixel|airtag)|airtag|popsocket|"
     r"sg(?:a|fold|flip)\w*\b|iph\d|redmi|(?:cover|guscio|custodia) protettiv|guscio di protezione|(?:retro )?copertina|filtro di protezione visiva|smart ring|caricatore usb|cavo usb|magsafe|fast charge|batteria esterna"),
    ("informatica", {"it": "Informatica", "de": "Computer", "fr": "Informatique"},
     r"notebook|laptop|macbook|chromebook|pc\b|computer|monitor (?!per bambini|iii|ii)|\d+ (?:uhd|qhd|dqhd|fhd|wqhd).{0,12}monitor|ssd|hard ?disk|disco (?:fisso|rigido)|festplatte|"
     r"stampant|drucker|imprimante|toner|cartucci\w+.{0,20}(?:inchiostro|stamp)|inchiostro|tinte\b|router|mesh|switch.{0,12}(?:port|gigabit)|cavo (?:di rete|ethernet|hdmi|displayport)|patch|lan\b|ethernet|"
     r"mouse|maus\b|mauspad|tastier|tastatur|clavier|grafikkarte|gpu|scheda (?:video|madre|di rete|di sviluppo)|esp32|arduino|raspberry|webcam|docking|"
     r"hub usb|usb hub|chiavetta|usb-?stick|memory stick|wifi extender|ripetitore|nas\b|filament|3d-druck|stylus|penna (?:touch|per tablet)|nordvpn|informatic|informatique|"
     r"acer (?:\w+ ){0,2}(?:dongle|adattatore|docking)|garanzia|"
     r"hdmi|displayport|cat ?\d|cavo (?:modulare|per displayport)|schermo? privacy|blickschutz|flash ?drive|dual drive|chiavett|scheda sim|pci|memoria ram|ddr\d|corsair(?! hs)|dicota|tucano|port designs|etichett|biglietti da visita|brother|dymo|hp premium|verbatim|wlan|access point|microsoft|usb-[ac] (?:micro|auf)"),
    ("foto", {"it": "Foto, video e sicurezza", "de": "Foto, Video und Sicherheit", "fr": "Photo, vidéo et sécurité"},
     r"fotocamer|foto ?camera|kamera|appareil photo|videocamer|telecamer|camcorder|action ?cam|dash ?cam|webcam di|endoscopi|boroscop|obiettiv|objektiv|teleobiettiv|nikkor|sony (?:fe|e|alpha|np)\b|"
     r"canon (?:lc|lp|es|ew|et|eos|rf|ef|nb|bg)|nikon|fujifilm|instax|rollei|lowepro|manfrotto|gopro|insta360|dji\b|gimbal|drone|droni\b|drohne|"
     r"treppied|stativ|cavallett\w+ foto|parasole|gegenlicht|streulicht|patona|hama travel|sdxc|microsd|micro sd|sd-karte|speicherkarte|schede? (?:di memoria|sd)|binocol|fernglas|telescopi|"
     r"borsa per macchina fotografica|macchina fotografica|sorveglianza|überwachung|reolink|arlo|tapo c\d|blink|videocitofon|ring (?:video|battery)|softbox|ring light|luce per streaming|"
     r"filtro (?:uv|polarizz|nd)|cullmann|flash\b|extreme pro sd|unità flash|np-|videocamera"),
    ("tv_audio", {"it": "TV e audio", "de": "TV und Audio", "fr": "TV et audio"},
     r"(?:smart[ -]?)?tv\b|televisor|fernseher|téléviseur|oled|qled|soundbar|cuffi|kopfhörer|casque|airpods|earbuds|earphone|auricolar|headphone|headset|lautsprecher|speaker|altoparlant|"
     r"enceinte|cassa bluetooth|wh-\d|wf-\d|beamer|proiettor(?!e led)|projektor|audio\b|microfon|mikrofon|maono|giradischi|plattenspieler|antenna|radio(?!comand)|lettore (?:mp3|cd|dvd|blu)|"
     r"ricevitore|amplificator|verstärker|cavo (?:antenna|rca|jack|audio)|jack\b|telecomand|fire tv|chromecast|hitachi tv|lg \d{2}|samsung \d{2} |"
     r"sat\b|cavo satellitar|aux\d?\b|cable aux|dvd|blu-?ray|steelbook|\d?cd\b|vinyl|vinile|linkbuds|twins\b|music studio|blackshark|corsair hs|lettore|stazione radio|sveglia|lp\b|supporto per montaggio tv|montaggio a parete"),
    ("giochi", {"it": "Giochi e videogiochi", "de": "Spielzeug und Gaming", "fr": "Jeux et jeux vidéo"},
     r"lego|playmobil|gioc(?:o|hi)\b|giocattol|spielzeug|spiel\b|jouet|playstation|ps[45]\b|xbox|nintendo|joy-con|controller|videogioc|poltrona da gaming|sedia gaming|pokémon|pokemon|"
     r"funko|tonies|pop mart|blind box|scatola (?:misteriosa|a sorpresa)|squishy|needoh|antistress|peluche|plüsch|bambol|puppe|barbie|hot wheels|ravensburger|puzzle|carte? (?:da gioco|collezion)|"
     r"action figure|figurin|personaggi da collezione|modellin|musicbox|lexibook|dollhouse|calendario dell.avvento|cubo|"
     r"pdp\b|powera|turtle beach|razer|fight stick|squishmallows|meta quest|quest \d|toy\b|charging dock"),
    ("elettrodomestici", {"it": "Elettrodomestici e cucina", "de": "Haushalt und Küche", "fr": "Électroménager et cuisine"},
     r"aspirapolver|staubsaug|aspirateur|aspirator|lavapaviment|dyson|roomba|robot (?:aspir|lavavetri|da cucina)|tineco|lavatric|waschmaschine|asciugatric|trockner|lavastovigl|geschirrsp|"
     r"frigo|congelator|kühlschrank|gefrier|macchin\w+ (?:da|del|per) caffè|caffè|kaffee|machine à café|magnifica|nespresso|jura|friggitric|airfryer|heissluft|heißluft|forno|fornell|backofen|"
     r"microond|mikrowelle|mixer|frullator|frullin|küchenmaschine|bimby|thermomix|kenwood|de'longhi|delonghi|tostapan|toaster|bollitor|wasserkocher|cuociriso|raclette|fondue|piastra (?:per|da|a) (?:cucina|waffel|induzione)|"
     r"ferro da stiro|bügeleisen|deumidificator|umidificator|ventilator|condizionator|stufa|termoventilator|heizlüfter|purificator|sacchett\w+ (?:di alluminio|per aspir|raccogli)|filtro (?:hepa|combinato|acqua)|"
     r"padell|pentol|pfanne|topf\b|coltell\w+ da cucina|set di coltelli|grattugi|tagliabiscott|utensil\w+ da cucina|cucina|posat|piatti\b|bicchier|tazz|borracci|trinkflasche|contenitor\w+.{0,20}aliment|lunch ?box|"
     r"elettrodomest|électroménager|"
     r"xavax|smeg|tefal|cuisinart|russell hobbs|tristar|solis|wmf|krups|koenic|sage\b|brita|swirl|ohmex|electrolux|haier|candy|hoover|macchina per espresso|espresso|sbattitor|montalatte|schiumalatte|miscelator|tritatutt|tritacarne|centrifug|vaporier|stiratric|ferri da stiro|stiro|sottovuot|cappa\b|induzion|piano cottura|cottura|bistecch|griglia a contatto|cavatapp|scaldabagno|philips (?:xw|fy|ep|sth|hd|hr|ac)\d|fackelmann|tescoma|lebensmittel|chutney|pulver\b|tee beutel|thunfisch|nudel|schoko|cioccolat|vino\b|wein\b|snack|kekse|pasta\b|olio (?:d|extra)|\d+ ?x ?\d+ ?(?:g|ml|l)\b|protein|macchina per ice|accumulatore"),
    ("auto", {"it": "Auto e moto", "de": "Auto und Motorrad", "fr": "Auto et moto"},
     r"auto\b|automobil|(?:per|da) moto\b|moto\b|motociclett|motorrad|parabrezza|cruscott|fanal|fendinebbia|faro (?:posterior|anterior)|volante|sedil|coprisedil|car (?:jump|booster|play)|carplay|jump starter|"
     r"avviator\w+ (?:di emergenza|batteria)|pneumatic|cerchion|tergicristall|motorex|casco\w* (?:moto|integrale)|(?:borsa|zaino|supporto|lucidatric|cuscin|caricator\w*|lamp\w+|luc[ei]|strisc\w+|telecamera|protezione|adesiv\w+|"
     r"pellicola|staffa|auricolar\w*|interfono).{0,55}\b(?:(?:per|da|dell.|interni) ?(?:auto|moto|casco)|parabrezza|posteriore)\b|obd|portiera|targa\b|autoradio|"
     r"indicatore di direzione|navigator"),
    ("bellezza", {"it": "Salute e bellezza", "de": "Gesundheit und Beauty", "fr": "Santé et beauté"},
     r"rasoi|rasier|regolabarb|tagliacapell|epilator|spazzolin|zahnbürst|brosse à dents|oral-b|dentifric|zahnpasta|idropulsor|phon\b|föhn|haartrockner|sèche-cheveux|asciugacapell|haarglätter|"
     r"piastr\w+.{0,25}capell|spazzola (?:volumizz|per capelli|liscia)|air wand|babyliss|ghd\b|arricciacapell|shampoo|balsamo|conditioner|capelli\b(?! accessori)|haar(?:pflege|öl|maske)|profum|parfum|eau de|edp\b|edt\b|"
     r"crema (?:man|vis|corp|anti|idrat|sol|nutri|setif)|creme\b|siero|serum|lozion|sonnencreme|make-?up|mascara|lippenstift|rossett|palette|fondotint|blush|smalto per|nagellack|nagel|unghie|manicur|trucc|skin ?care|"
     r"deodorant|duschgel|bagnoschiuma|sapon|seife|ceru?me|orecchie.{0,30}pulizi|curett|portapillol|medicinal|massag|termofor|beurer|misurator\w+ di pression|termometr\w+ (?:front|cl|auric)|cerott|integrator|vitamin|"
     r"beauty|bellezza|beauté|kérastase|redken|medavita|davines|tigi\b|wella|l.or[eé]al|k18|olaplex|nivea|remington (?:mb|s|d|ci|pr|hc)|braun (?:series|\d)|"
     r"sonicare|testin\w+ (?:di|per|spaz)|testine|rifinitor|bilancia(?! da cucina)|pesapersone|terraillon|ipl\b|rimmel|lipstick|catrice|essence|maybelline|multi-gyn|panasonic es|caramelle gommose|kapseln|capsul\w+ (?:veg|di)|nahrungserg|solar(?:ium)? creme"),
    ("sport", {"it": "Sport e tempo libero", "de": "Sport und Freizeit", "fr": "Sport et loisirs"},
     r"running|corsa\b|trail|sci\b|ski\b|snowboard|alpinism|trekking|hiking|escursion|campeggi|camping|tenda\b(?! da sole)|zelt\b|sacco a pelo|schlafsack|fitness|palestr|manubri\b|hantel|yoga|tapis roulant|laufband|laufschuh|"
     r"ellittic|bowflex|cyclette|heimtrainer|bici|cicl(?:ismo|ocomputer)|fahrrad|vélo|monopattin|e-scooter|pesca\b|canna da pesca|angel(?:rute|n)|nuoto|piscina|sup\b|tennis|padel|calci(?:o|etto)\b|fußball|pallon|basket\b|"
     r"sport(?:iv\w*)?\b|garmin (?:forerunner|edge|fenix|instinct)|idratazione|torci\w+.{0,45}(?:campegg|tattic|caccia)|frontal|stirnlampe|moschetton|coltellin|"
     r"tapis|treadmill|wandersocken|funktions"),
    ("moda", {"it": "Moda", "de": "Mode", "fr": "Mode"},
     r"scarp|schuh|chaussur|sneaker|stival|stiefel|sandal|ciabatt|slipper|flip ?flop|infradito|havaianas|adilette|giacc|jacke|veste\b|piumin|parka|cappott|mantel|bomber|trench|gilet|smanicat|jeans|pantalon|hose\b|chino|leggings|"
     r"tights|shorts|felpa|hoodie|sweat|pullover|maglion|maglia|maglietta|t-?shirt|shirt|hemd|camici|polo\b|tee\b|top\b|vestit|kleid|abito|gonn|rock\b|calz|socken|socks|strümpf|intimo|boxer|slip\b|reggisen|bralette|bikini|costume da bagno|pigiam|"
     r"cintur[ae]\b|gürtel|cappell|beret|beanie|mütze|sciarp|schal\b|guanti|handschuh|bors[ae]\b|tasche|sac\b|marsupi|zain|rucksack|sac à dos|portafogl|geldbörse|trolley|valigi|koffer|orolog|uhr\b|montre|necklace|earrings|bracelet|pendant|"
     r"(?:ring|band|chain|sautoir)\b.{0,30}\(|body chain|collan|anell[oi]\b|orecchin|bracciale|gioiell|schmuck|spill[ae]\b|occhial|sonnenbrille|hilfiger|levi|boss\b|marc o|camel active|noos|jordan|dunk|yeezy|adidas superstar|"
     r"new balance|converse|puma|reebok|adidas|nike|ua\b|under armour|completo|moda\b|mode\b|"
     r"boardshort|volley|jersey|fleece|sohle|boots?\b|ballerin|damen|herren|unisex|(?:jungen|mädchen)|body\b|s\.oliver|falke|wallet\b|crosby|women.s|men.s|men\b|relaxed|regular fit|slim\b|sneakers|portachiav"),
    ("casa", {"it": "Casa, giardino e fai da te", "de": "Haus, Garten und Werkzeug", "fr": "Maison, jardin et bricolage"},
     r"trapan|bohrmaschine|perceuse|avvitator|akkuschraub|smerigliat|motoseg|seghett|handsäge|säge\b|martell|cacciavit|schraub|chiav\w+ (?:di|dinamo|ingles|a )|mandrin|pinz[ae]\b|zange|saldator|attrezz|utensil|werkzeug|outil|metro laser|"
     r"multimetr|tester|misurator|taglierin|lucidatric|graffett|colla\b|adesiv|kleber|nastro|vit[ei]\b|giardin|garten|jardin|tagliaerb|rasenmäh|tondeuse|cesoi|potatura|irrigazion|innaffi|piant[ae]\b|barbecue|grill|"
     r"lampad|lamp[ei]?\b|leuchte|luc[ei]\b|led\b|torci|lantern|faro\b|faretto|philips hue|glas\b|materass|matratze|cuscin|kissen|piumon|copripiumin|lenzuol|bettwäsche|copert|decke\b|tappet|teppich|tend[ae]\b|asciugaman|handtuch|"
     r"mobil[ei]\b|möbel|meuble|scaffal|regal\b|armadi|sedi[ae]\b|stuhl|tavol|tisch\b|scrivania|divan|sofa|scatol|contenitor|organizer|portapenn|gancio|ganci\b|specchi|cornic|vas[oi]\b|candel|kerze|velas|diffusor|decorazion|"
     r"natal|weihnacht|prolung|presa\b|multipresa|steckdos|spina\b|bticino|interruttor|schalter|sensor|termostat|serratur|lucchett|batteri|akku|pil[ae]\b|varta|pannell\w+ solar|solare|solar|inverter|generator|detergent|swiffer|"
     r"detersiv|waschmittel|pulizia|pulitor|spugn|mocio|pann[oi]\b|scop[ae]\b|cestin|mülleimer|animal|cani\b|cane\b|gatt[oi]\b|hund|katze|acquari|quaderno|penn[ae]\b|fineliner|ordner|mappe|staedtler|cartolin|carta\b|"
     r"dischi abrasivi|schleif|alberts|bosch professional|piastra forata|pennarell|taccuin|clairefontaine|lettiera|mangim|igrometr|stazione meteorolog|meteorolog|rilevator|rivelator|zigbee|miscelatore (?:lavabo|doccia)|wasserhahn|stendibiancheria|tubo|ventola|alimentatore|cavo di aliment|wiz\b|hue\b|philips paw"),
]
OTHER = ("altro", {"it": "Altro", "de": "Weiteres", "fr": "Autres"})
# negozi per adulti: categoria a parte, mai in home, mai su Google, mai su Facebook (decisione di Giuseppe)
ADULT = ("adulti", {"it": "Adulti 18+", "de": "Erwachsene 18+", "fr": "Adultes 18+"})


# negozi che vendono un solo genere: valgono quando il nome non dice nulla
SHOP_DEFAULT = {"maxi sport": "sport", "onestreet": "moda", "celebre store": "bellezza", "natkina": "moda", "acer it": "informatica"}
# articoli per adulti venduti da negozi normali (es. MediaMarkt): stessa regola di Sedusia, solo nella pagina 18+
ADULT_RX = re.compile(r"(?<![a-zà-ÿ])(?:satisfyer|vibrator|dildo|womanizer|we-vibe|sextoy|sex toy|lovense|masturbator)", re.I)
SHOP_ONLY = {"celebre store": "bellezza", "natkina": "moda", "onestreet": "moda"}
_RX = [(cid, re.compile(r"(?<![a-zà-ÿ0-9])(?:" + rx + ")", re.I)) for cid, _, rx in CATEGORIES]
_MAXI = re.compile(r"^(uomo|donna|bambin[oa]|unisex)\b", re.I)


def _find(text: str) -> str:
    """Vince la parola chiave che compare per prima: nei nomi dei prodotti il tipo di articolo sta all'inizio,
    dopo vengono le compatibilità ("auricolare per casco moto" resta un auricolare). A pari posizione vince l'ordine sopra."""
    best, pos = None, 10 ** 6
    for cid, rx in _RX:
        m = rx.search(text)
        if m and m.start() < pos:
            best, pos = cid, m.start()
    return best


def is_adult_name(name: str) -> bool:
    return bool(ADULT_RX.search(name or ""))


def categorize(name: str, raw_category: str = "", shop: str = "") -> str:
    if ADULT_RX.search(name or ""):
        return ADULT[0]
    s = (shop or "").strip().lower()
    if s in SHOP_ONLY:
        return SHOP_ONLY[s]
    if s == "maxi sport":            # i nomi iniziano con il reparto: Running, Sci, Snowboard… oppure Uomo / Donna
        return "moda" if _MAXI.match(name or "") else "sport"
    return _find(name or "") or _find(raw_category or "") or SHOP_DEFAULT.get(s) or OTHER[0]


def label(cid: str, lang: str) -> str:
    if cid == ADULT[0]:
        return ADULT[1].get(lang, ADULT[1]["it"])
    for c, names, _ in CATEGORIES:
        if c == cid:
            return names.get(lang, names["it"])
    return OTHER[1].get(lang, OTHER[1]["it"])


ORDER = [c[0] for c in CATEGORIES] + [OTHER[0]]
