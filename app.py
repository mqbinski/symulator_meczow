import streamlit as st
import numpy as np
import time

# Konfiguracja strony
st.set_page_config(page_title="Symulator Meczu Piłkarskiego", page_icon="⚽", layout="centered")

# Baza drużyn pogrupowana na ligi i kontynenty: "Liga": {"Pełna nazwa": siła}
LIGI_I_DRUZYNY = {
    "🌍 Reprezentacje – Europa": {
        "Hiszpania": 82.0, "Francja": 85.9, "Niemcy": 75.5, "Portugalia": 73.7,
        "Holandia": 75.6, "Anglia": 82.5, "Belgia": 75.7, "Włochy": 66.5,
        "Austria": 63.6, "Chorwacja": 67.4, "Szwajcaria": 65.1, "Dania": 57.4,
        "Ukraina": 54.0, "Turcja": 59.0, "Czechy": 49.6, "Polska": 51.1,
        "Węgry": 52.5, "Szkocja": 52.3, "Norwegia": 76.9, "Serbia": 52.7,
        "Rosja": 51.4, "Walia": 49.7, "Szwecja": 54.9, "Słowacja": 49.4,
        "Słowenia": 50.1, "Irlandia": 46.9, "Albania": 46.5, "Rumunia": 48.8,
        "Finlandia": 44.4, "Irlandia Północna": 45.4, "Bośnia i Hercegowina": 53.7,
        "Islandia": 44.5, "Macedonia Północna": 46.3, "Czarnogóra": 44.6,
        "Kosowo": 47.2, "Gruzja": 46.1, "Grecja": 41.7, "Bułgaria": 39.8,
        "Armenia": 35.9, "Kazachstan": 35.0, "Białoruś": 25.7, "Azerbejdżan": 30.3,
        "Estonia": 26.6, "Litwa": 25.5, "Łotwa": 24.1, "Cypr": 25.9,
        "Mołdawia": 25.4, "Luksemburg": 17.6, "Malta": 16.6, "Wyspy Owcze": 19.0,
        "Liechtenstein": 5.9, "Andora": 4.1, "Gibraltar": 2.2, "San Marino": 0.0
    },
    "🌎 Reprezentacje – Ameryka Płd. i Płn.": {
        "Argentyna": 80.8, "Brazylia": 76.6, "Urugwaj": 58.3, "Kolumbia": 66.8,
        "Chile": 52.3, "Ekwador": 55.4, "Wenezuela": 51.0, "Peru": 49.0,
        "Paragwaj": 52.4, "Boliwia": 44.0, "Kanada": 62.6, "USA": 66.3,
        "Meksyk": 64.6, "Kostaryka": 48.0, "Panama": 45.3, "Gwatemala": 44.3,
        "Honduras": 43.4, "Salwador": 42.7, "Jamajka": 40.6
    },
    "🌏 Reprezentacje – Afryka, Azja i Oceania": {
        "Maroko": 74.0, "Nigeria": 49.5, "Senegal": 72.0, "Tunezja": 47.0,
        "Algieria": 48.9, "Kamerun": 45.4, "DR Konga": 44.3, "Ghana": 47.0,
        "Egipt": 47.7, "Wybrzeże Kości Słoniowej": 46.4, "RPA": 44.3,
        "Wyspy Zielonego Przylądka": 39.3, "Japonia": 57.0, "Iran": 53.3,
        "Arabia Saudyjska": 46.3, "Korea Południowa": 51.0, "Izrael": 46.7,
        "Irak": 47.0, "Australia": 50.0, "Nowa Zelandia": 44.7,
        "Uzbekistan": 45.2, "Jordania": 45.1, "Katar": 41.0, "Korea Północna": 41.0
    },
    "🏴󠁧󠁢󠁥󠁮󠁧󠁿 Anglia (Premier League / Championship)": {
        "Manchester City": 91.3, "Liverpool": 92.5, "Chelsea": 85.8, "Arsenal": 95.4,
        "Tottenham Hotspur": 81.7, "Manchester United": 75.5, "West Ham United": 64.6,
        "Crystal Palace": 77.4, "Wolverhampton": 60.9, "Leeds United": 62.1,
        "Nottingham Forest": 66.0, "Leicester City": 55.8, "Everton": 70.0,
        "Bournemouth": 76.7, "Southampton": 57.9, "Aston Villa": 74.0,
        "Fulham": 70.8, "Brentford": 67.1, "Brighton": 70.7, "Newcastle United": 80.8,
        "Ipswich Town": 58.6, "Burnley": 60.7, "Luton Town": 56.6,
        "Middlesbrough": 56.1, "West Bromwich Albion": 55.3, "Norwich City": 55.0,
        "Hull City": 54.3, "Sheffield United": 54.1, "Swansea City": 53.3,
        "Stoke City": 52.4, "Watford": 52.1, "Sunderland": 64.1
    },
    "🇵🇱 Polska (PKO BP Ekstraklasa)": {
        "Legia Warszawa": 58.6, "Lech Poznań": 59.7, "Raków Częstochowa": 56.3,
        "Jagiellonia Białystok": 59.3, "Pogoń Szczecin": 57.1, "Śląsk Wrocław": 54.7,
        "Górnik Zabrze": 58.5, "Piast Gliwice": 54.7, "Cracovia": 54.2,
        "Zagłębie Lubin": 54.8
    },
    "🇩🇪 Niemcy (Bundesliga / 2. Bundesliga)": {
        "Bayern Monachium": 89.7, "Borussia Dortmund": 82.0, "Bayer Leverkusen": 93.3,
        "RB Lipsk": 81.6, "VfB Stuttgart": 82.9, "Eintracht Frankfurt": 70.1,
        "TSG Hoffenheim": 69.3, "FSV Mainz 05": 68.9, "SC Freiburg": 68.1,
        "Werder Brema": 66.7, "VfL Wolfsburg": 63.7, "Borussia M'gladbach": 63.2,
        "Union Berlin": 62.4, "FC Augsburg": 61.3, "1. FC Köln": 59.6,
        "Hamburger SV": 57.6, "Hertha BSC": 54.5, "Schalke 04": 53.7
    },
    "🇪🇸 Hiszpania (La Liga)": {
        "Real Madryt": 95.6, "FC Barcelona": 88.8, "Villarreal": 76.8,
        "Sevilla": 68.7, "Atlético Madryt": 82.3, "Girona": 81.0,
        "Real Sociedad": 80.3, "Athletic Bilbao": 78.9, "Real Betis": 71.3,
        "Celta Vigo": 66.5, "Valencia": 65.7, "Getafe": 62.5,
        "Espanyol": 56.4, "Granada": 55.9
    },
    "🇮🇹 Włochy (Serie A)": {
        "Juventus": 83.3, "AC Milan": 82.1, "Inter Mediolan": 94.2,
        "SSC Napoli": 77.9, "Atalanta": 84.7, "AS Roma": 81.2,
        "Fiorentina": 75.7, "Bologna": 81.6, "Lazio": 80.2,
        "Torino": 74.0, "Monza": 65.3, "Udinese": 63.0
    },
    "🇫🇷 Francja (Ligue 1)": {
        "Paris Saint-Germain": 92.0, "OGC Nice": 72.5, "AS Monaco": 79.5,
        "Lille OSC": 77.2, "RC Lens": 75.0, "Olympique Marsylia": 73.7,
        "Olympique Lyon": 72.2, "Stade Brestois": 71.9, "Stade Rennais": 71.6,
        "Toulouse": 65.5, "Guingamp": 63.4, "Stade de Reims": 62.9
    },
    "🇵🇹🇳🇱🇧🇪 Portugalia, Holandia i Belgia": {
        "Benfica Lizbona": 79.3, "Sporting CP": 83.8, "FC Porto": 80.6,
        "SC Braga": 67.3, "Feyenoord Rotterdam": 76.3, "AZ Alkmaar": 58.7,
        "PSV Eindhoven": 80.1, "FC Twente": 61.0, "Ajax Amsterdam": 59.0,
        "Royal Antwerp": 72.2, "KAA Gent": 64.1, "RSC Anderlecht": 67.9,
        "Club Brugge": 78.3, "Union Saint-Gilloise": 73.4, "KRC Genk": 59.9
    },
    "🌐 Pozostałe ligi świata": {
        "FC Basel (Szwajcaria)": 66.6, "Panathinaikos (Grecja)": 58.0,
        "Olympiakos Pireus (Grecja)": 67.1, "Fenerbahçe (Turcja)": 74.6,
        "Galatasaray (Turcja)": 74.3, "Beşiktaş (Turcja)": 55.2,
        "Al-Hilal (Arabia Saud.)": 72.9, "Al-Nassr (Arabia Saud.)": 62.8,
        "Slavia Praga (Czechy)": 69.5, "Sparta Praga (Czechy)": 68.3,
        "Viktoria Pilzno (Czechy)": 58.9, "RB Salzburg (Austria)": 68.5,
        "Sturm Graz (Austria)": 66.1, "Dinamo Zagrzeb (Chorwacja)": 67.5,
        "Bodø/Glimt (Norwegia)": 66.9, "Molde FK (Norwegia)": 58.1,
        "Malmö FF (Szwecja)": 58.1, "APOEL Nikozja (Cypr)": 58.0,
        "FC Kopenhaga (Dania)": 66.3, "Maccabi Tel Awiw (Izrael)": 65.9,
        "Celtic Glasgow (Szkocja)": 65.1, "Rangers FC (Szkocja)": 62.7,
        "Inter Miami (USA)": 57.9, "Inna drużyna (BASE)": 53.6
    }
}


# Automatyczne połączenie wszystkich lig w jeden słownik (żeby reszta kodu działała bez zmian)
SLOWNIK_DRUZYN = {}
for druzyny_w_lidze in LIGI_I_DRUZYNY.values():
    SLOWNIK_DRUZYN.update(druzyny_w_lidze)

ZAWODNICY = {
    "Polska": ["R. Lewandowski", "P. Zieliński", "K. Świderski", "N. Zalewski", "S. Szymański", "J. Kiwior"],
    "Francja": ["K. Mbappé", "A. Griezmann", "O. Dembélé", "M. Thuram", "B. Barcola", "A. Tchouaméni"],
    "Anglia": ["H. Kane", "J. Bellingham", "B. Saka", "P. Foden", "C. Palmer", "D. Rice"],
    "Hiszpania": ["L. Yamal", "N. Williams", "D. Olmo", "Á. Morata", "Rodri", "Pedri"],
    "Niemcy": ["J. Musiala", "F. Wirtz", "K. Havertz", "N. Füllkrug", "I. Gündoğan", "J. Kimmich"],
    "Portugalia": ["C. Ronaldo", "B. Fernandes", "R. Leão", "B. Silva", "D. Jota", "Vitinha"],
    "Argentyna": ["L. Messi", "L. Martínez", "J. Álvarez", "A. Mac Allister", "R. De Paul", "E. Fernández"],
    "Brazylia": ["Vinícius Júnior", "Rodrygo", "Raphinha", "Endrick", "B. Guimarães", "L. Paquetá"],
    "Włochy": ["M. Retegui", "N. Barella", "F. Chiesa", "G. Raspadori", "L. Pellegrini", "A. Bastoni"],
    "Holandia": ["C. Gakpo", "X. Simons", "M. Depay", "W. Weghorst", "T. Reijnders", "D. Dumfries"],
    "Real Madryt": ["K. Mbappé", "Vinícius Júnior", "J. Bellingham", "Rodrygo", "F. Valverde", "B. Díaz"],
    "FC Barcelona": ["R. Lewandowski", "L. Yamal", "Raphinha", "D. Olmo", "Pedri", "F. Torres"],
    "Manchester City": ["E. Haaland", "P. Foden", "K. De Bruyne", "B. Silva", "J. Doku", "J. Gvardiol"],
    "Liverpool": ["M. Salah", "L. Díaz", "D. Núñez", "D. Jota", "C. Gakpo", "D. Szoboszlai"],
    "Arsenal": ["B. Saka", "K. Havertz", "M. Ødegaard", "G. Martinelli", "L. Trossard", "D. Rice"],
    "Bayern Monachium": ["H. Kane", "J. Musiala", "M. Olise", "L. Sané", "S. Gnabry", "J. Kimmich"],
    "Inter Mediolan": ["L. Martínez", "M. Thuram", "H. Çalhanoğlu", "N. Barella", "F. Dimarco", "M. Taremi"],
    "Paris Saint-Germain": ["O. Dembélé", "B. Barcola", "G. Ramos", "Vitinha", "W. Zaïre-Emery", "A. Hakimi"],
    "Legia Warszawa": ["M. Gual", "B. Kapustka", "Luquinhas", "R. Morishita", "T. Pekhart", "P. Wszołek"],
    "Lech Poznań": ["M. Ishak", "A. Sousa", "P. Wålemark", "D. Håkans", "A. Kozubal", "R. Murawski"],
    "Jagiellonia Białystok": ["J. Imaz", "A. Pululu", "K. Hansen", "J. Kubicki", "M. Churlinov", "T. Romanczuk"],
    "Raków Częstochowa": ["J. Brunes", "I. López", "W. Kochergin", "J. Ameyaw", "G. Berggren", "F. Tudor"]
}

NAZWISKA_REGIONY = {
    "Polska": ["Kowalski", "Nowak", "Wiśniewski", "Wójcik", "Kamiński", "Lewandowski", "Zieliński", "Szymański", "Dąbrowski", "Kozłowski"],
    "Anglia": ["Smith", "Johnson", "Williams", "Brown", "Jones", "Taylor", "Wilson", "Evans", "Walker", "White"],
    "Hiszpania": ["García", "Rodríguez", "Martínez", "López", "González", "Pérez", "Sánchez", "Ramírez", "Torres", "Ruiz"],
    "Niemcy": ["Müller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker", "Schulz", "Hoffmann"],
    "Francja": ["Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand", "Leroy", "Moreau"],
    "Włochy": ["Rossi", "Russo", "Ferrari", "Esposito", "Bianchi", "Romano", "Colombo", "Ricci", "Marino", "Greco"],
    "Swiat": ["Silva", "Santos", "Costa", "Pereira", "Alves", "Fernandes", "Novak", "Horvat", "Kovács", "Jensen"]
}

INICJALY = ["A.", "B.", "C.", "D.", "E.", "F.", "G.", "H.", "J.", "K.", "L.", "M.", "N.", "P.", "R.", "S.", "T."]

def wygeneruj_kadre_meczu(druzyna, liga):
    if druzyna in ZAWODNICY:
        return ZAWODNICY[druzyna]
    if "Polska" in liga:
        pula = NAZWISKA_REGIONY["Polska"]
    elif "Anglia" in liga:
        pula = NAZWISKA_REGIONY["Anglia"]
    elif "Hiszpania" in liga or "Ameryka Płd." in liga:
        pula = NAZWISKA_REGIONY["Hiszpania"]
    elif "Niemcy" in liga:
        pula = NAZWISKA_REGIONY["Niemcy"]
    elif "Francja" in liga:
        pula = NAZWISKA_REGIONY["Francja"]
    elif "Włochy" in liga:
        pula = NAZWISKA_REGIONY["Włochy"]
    else:
        pula = NAZWISKA_REGIONY["Swiat"]

    wylosowane = np.random.choice(pula, size=6, replace=False)
    return [f"{np.random.choice(INICJALY)} {nazwisko}" for nazwisko in wylosowane]

def wylosuj_strzelca(kadra_druzyny):
    wagi = [0.32, 0.24, 0.16, 0.12, 0.09, 0.07][:len(kadra_druzyny)]
    wagi = np.array(wagi) / np.sum(wagi)
    return np.random.choice(kadra_druzyny, p=wagi)


# Nagłówek strony
st.title("⚽ Symulator Meczu Piłkarskiego")
st.markdown("Wybierz ligę oraz drużyny w panelu po lewej stronie, ustaw taktykę i kliknij **Rozpocznij mecz**.")

# Panel boczny
with st.sidebar:
    st.header("⚙️ Ustawienia meczu")
    lista_lig = list(LIGI_I_DRUZYNY.keys())

    # Wybór gospodarza
    st.subheader("🏠 Gospodarze")
    liga1 = st.selectbox("Liga / kategoria (gospodarze)", lista_lig, index=0)
    dostepne1 = sorted(list(LIGI_I_DRUZYNY[liga1].keys()))
    domyslny1 = dostepne1.index("Francja") if "Francja" in dostepne1 else 0
    team1 = st.selectbox("Drużyna gospodarzy", dostepne1, index=domyslny1)

    # Wybór gościa
    st.subheader("✈️ Goście")
    liga2 = st.selectbox("Liga / kategoria (goście)", lista_lig, index=0)
    dostepne2 = sorted(list(LIGI_I_DRUZYNY[liga2].keys()))
    domyslny2 = dostepne2.index("Anglia") if "Anglia" in dostepne2 else 0
    team2 = st.selectbox("Drużyna gości", dostepne2, index=domyslny2)

    st.caption(f"Siła drużyn: **{team1}** ({SLOWNIK_DRUZYN[team1]}) vs **{team2}** ({SLOWNIK_DRUZYN[team2]})")

    st.divider()
    style_gry = {
        "1. Autobus 🚌": (0.65, 0.65, 0.50),
        "2. Defensywny 🛡️": (0.85, 0.85, 0.75),
        "3. Zrównoważony ⚖️": (1.00, 1.00, 1.00),
        "4. Ofensywny ⚔️": (1.20, 1.15, 1.30),
        "5. All Out Attack 🔥": (1.45, 1.40, 1.65)
    }

    styl1 = st.selectbox(f"Taktyka: {team1}", list(style_gry.keys()), index=2)
    styl2 = st.selectbox(f"Taktyka: {team2}", list(style_gry.keys()), index=2)

    st.divider()
    czy_gospodarz = st.checkbox("Przewaga własnego stadionu (kibice gospodarzy)", value=True)
    czy_dogrywka = st.checkbox("Dogrywka i karne w przypadku remisu", value=False)

    tempo_opcje = {
        "Natychmiastowa": 0.0,
        "Bardzo szybko": 0.03,
        "Szybko": 0.08,
        "Normalnie": 0.2,
        "Wolno": 0.4
    }
    wybrane_tempo = st.select_slider("Tempo symulacji", options=list(tempo_opcje.keys()), value="Szybko")
    opoznienie = tempo_opcje[wybrane_tempo]

    start_btn = st.button("▶️ Rozpocznij mecz", type="primary", use_container_width=True)

# Logika symulacji po kliknięciu przycisku
# Logika symulacji po kliknięciu przycisku
if start_btn:
    if team1 == team2:
        st.warning("Wybrałeś dwie identyczne drużyny!")

    slownik = SLOWNIK_DRUZYN
    prob = 0.0105
    faworyt = max(slownik[team1], slownik[team2])
    roznica = abs(slownik[team1] - slownik[team2])

    if faworyt == slownik[team1]:
        if roznica < 30:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 3600
            prob2 = prob + (slownik[team2] - slownik[team1]) / 5600
        elif roznica < 45:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 3200
            prob2 = prob + (slownik[team2] - slownik[team1]) / 5200
        elif roznica < 60:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 2100
            prob2 = prob + (slownik[team2] - slownik[team1]) / 5200
        elif roznica < 75:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 1800
            prob2 = prob + (slownik[team2] - slownik[team1]) / 5000
        else:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 1600
            prob2 = prob + (slownik[team2] - slownik[team1]) / 5000
    else:
        if roznica < 30:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 5600
            prob2 = prob + (slownik[team2] - slownik[team1]) / 3600
        elif roznica < 45:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 5200
            prob2 = prob + (slownik[team2] - slownik[team1]) / 3200
        elif roznica < 60:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 5200
            prob2 = prob + (slownik[team2] - slownik[team1]) / 2100
        elif roznica < 75:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 5000
            prob2 = prob + (slownik[team2] - slownik[team1]) / 1800
        else:
            prob1 = prob + (slownik[team1] - slownik[team2]) / 5000
            prob2 = prob + (slownik[team2] - slownik[team1]) / 1600

    if slownik[team1] < 15:
        prob1 /= 4
    elif slownik[team1] < 25:
        prob1 /= 2

    if slownik[team2] < 15:
        prob2 /= 4
    elif slownik[team2] < 25:
        prob2 /= 2

    if czy_gospodarz:
        prob1 *= 1.08
        prob2 *= 0.92

    # Zastosowanie wybranej taktyki dla obu drużyn
    atak1, obrona1, inicjatywa1 = style_gry[styl1]
    atak2, obrona2, inicjatywa2 = style_gry[styl2]
    prob1 = prob1 * atak1 * obrona2
    prob2 = prob2 * atak2 * obrona1


    prob1 = max(prob1, 0.0003)
    prob2 = max(prob2, 0.0003)

    # Zmienne meczowe i statystyki
    a, b = 0, 0
    czerwona1, czerwona2 = 0, 0
    wydarzenia = []
    strzelcy1, strzelcy2 = [], []
    kadra1 = wygeneruj_kadre_meczu(team1, liga1)
    kadra2 = wygeneruj_kadre_meczu(team2, liga2)
    xg1, xg2 = 0.0, 0.0
    strzaly1, strzaly2 = 0, 0
    celne1, celne2 = 0, 0
    posiadanie_suma1, posiadanie_suma2 = 0.0, 0.0

    tablica_placeholder = st.empty()
    status_placeholder = st.empty()
    st.subheader("📋 Przebieg meczu")
    wydarzenia_placeholder = st.empty()

    def odswiez_widok(minuta_tekst, status_tekst="Mecz w toku..."):
        with tablica_placeholder.container():
            col1, col2, col3 = st.columns([2, 1, 2])
            s1_tekst = "<br>".join(strzelcy1) if strzelcy1 else ""
            s2_tekst = "<br>".join(strzelcy2) if strzelcy2 else ""
            col1.markdown(f"<h2 style='text-align: center; margin-bottom: 0;'>{team1}</h2><p style='text-align: center; font-size: 0.85em; color: gray;'>{s1_tekst}</p>", unsafe_allow_html=True)
            col2.markdown(
                f"<h1 style='text-align: center; color: #1f77b4; margin-bottom: 0;'>{a} : {b}</h1>"
                f"<p style='text-align: center;'>⏱️ {minuta_tekst}</p>",
                unsafe_allow_html=True
            )
            col3.markdown(f"<h2 style='text-align: center; margin-bottom: 0;'>{team2}</h2><p style='text-align: center; font-size: 0.85em; color: gray;'>{s2_tekst}</p>", unsafe_allow_html=True)
        status_placeholder.info(status_tekst)
        if wydarzenia:
            wydarzenia_placeholder.markdown("\n".join(wydarzenia[::-1]))

    def symuluj_doliczony_czas(bazowa_minuta, liczba_minut, pr1, pr2):
        global a, b, czerwona1, czerwona2, xg1, xg2, strzaly1, strzaly2, celne1, celne2, strzelcy1, strzelcy2
        for j in range(1, liczba_minut + 1):
            etykieta = f"{bazowa_minuta}+{j}'"
            czerw1, czerw2 = 0, 0

            skrrt = np.array([pr1 / (pr1 + pr2), pr2 / (pr1 + pr2)])
            skrrt_norm = skrrt / np.sum(skrrt)
            if skrrt_norm[0] < skrrt_norm[1]:
                skrrt_norm[0] += 0.05
                skrrt_norm[1] -= 0.05
            else:
                skrrt_norm[0] -= 0.05
                skrrt_norm[1] += 0.05

            czy_czerwo_dla_team1 = np.random.choice([0, 1], p=skrrt_norm)
            p_czerwo = [0.9996, 0.0004] if abs(a - b) > 3 else [0.9976, 0.0024]
            if np.random.choice([0, 1], p=p_czerwo) > 0:
                if czy_czerwo_dla_team1 > 0:
                    czerw1 = 1
                else:
                    czerw2 = 1

            if czerw1 == 1:
                czerwona1 += 1
                wydarzenia.append(f"- **{etykieta}** 🟥 Czerwona kartka dla **{team1}**!")
                if np.random.choice([0, 1], p=[0.8, 0.2]) > 0:
                    strzaly2 += 1
                    xg2 += 0.76
                    if np.random.choice([0, 1], p=[0.2, 0.8]) > 0:
                        b += 1
                        celne2 += 1
                        strzelec = wylosuj_strzelca(kadra2)
                        strzelcy2.append(f"⚽ {strzelec} {etykieta} (k.)")
                        wydarzenia.append(f"- **{etykieta}** ⚽ **GOL z rzutu karnego!** **{strzelec}** ({team2}) – {a}:{b}")
                    else:
                        wydarzenia.append(f"- **{etykieta}** ❌ Niewykorzystany rzut karny przez **{team2}**!")

            if czerw2 == 1:
                czerwona2 += 1
                wydarzenia.append(f"- **{etykieta}** 🟥 Czerwona kartka dla **{team2}**!")
                if np.random.choice([0, 1], p=[0.8, 0.2]) > 0:
                    strzaly1 += 1
                    xg1 += 0.76
                    if np.random.choice([0, 1], p=[0.2, 0.8]) > 0:
                        a += 1
                        celne1 += 1
                        strzelec = wylosuj_strzelca(kadra1)
                        strzelcy1.append(f"⚽ {strzelec} {etykieta} (k.)")
                        wydarzenia.append(f"- **{etykieta}** ⚽ **GOL z rzutu karnego!** **{strzelec}** ({team1}) – {a}:{b}")

                    else:
                        wydarzenia.append(f"- **{etykieta}** ❌ Niewykorzystany rzut karny przez **{team1}**!")

            if czerw1 > 0:
                pr1 *= 0.5 / czerw1
                pr2 *= 2 * czerw1
            if czerw2 > 0:
                pr1 *= 2 * czerw2
                pr2 *= 0.5 / czerw2

            gol1 = np.random.choice([0, 1], p=[1 - min(pr1, 0.99), min(pr1, 0.99)])
            gol2 = np.random.choice([0, 1], p=[1 - min(pr2, 0.99), min(pr2, 0.99)])

            if gol1 == 1:
                a += 1
                strzaly1 += 1
                celne1 += 1
                strzelec = wylosuj_strzelca(kadra1)
                if np.random.choice([0, 1], p=[0.92, 0.08]) == 1:
                    xg1 += 0.76
                    strzelcy1.append(f"⚽ {strzelec} {etykieta} (k.)")
                    wydarzenia.append(f"- **{etykieta}** ⚽ **GOL z rzutu karnego!** **{strzelec}** ({team1}) – {a}:{b}")
                else:
                    xg1 += np.random.uniform(0.18, 0.76)
                    strzelcy1.append(f"⚽ {strzelec} {etykieta}")
                    wydarzenia.append(f"- **{etykieta}** ⚽ **GOOOL! {strzelec}** ({team1}) – {a}:{b}")

            if gol2 == 1:
                b += 1
                strzaly2 += 1
                celne2 += 1
                strzelec = wylosuj_strzelca(kadra2)
                if np.random.choice([0, 1], p=[0.92, 0.08]) == 1:
                    xg2 += 0.76
                    strzelcy2.append(f"⚽ {strzelec} {etykieta} (k.)")
                    wydarzenia.append(f"- **{etykieta}** ⚽ **GOL z rzutu karnego!** **{strzelec}** ({team2}) – {a}:{b}")
                else:
                    xg2 += np.random.uniform(0.18, 0.76)
                    strzelcy2.append(f"⚽ {strzelec} {etykieta}")
                    wydarzenia.append(f"- **{etykieta}** ⚽ **GOOOL! {strzelec}** ({team2}) – {a}:{b}")


            odswiez_widok(etykieta, f"Doliczony czas gry (+{liczba_minut} min)")
            if opoznienie > 0:
                time.sleep(opoznienie)
        return pr1, pr2
# Pętla główna meczu (minuty 1-120)
    for i in range(1, 121):
        czerw1, czerw2 = 0, 0

        if roznica < 25:
            pr1 = prob1 + np.sqrt(a)/2900 + np.sqrt(b)/3400 if faworyt == slownik[team1] else prob1 + np.sqrt(a)/4000 + np.sqrt(b)/4500
            pr2 = prob2 + np.sqrt(a)/4500 + np.sqrt(b)/4000 if faworyt == slownik[team1] else prob2 + np.sqrt(a)/3400 + np.sqrt(b)/2900
        elif roznica < 40:
            pr1 = prob1 + np.sqrt(a)/2950 + np.sqrt(b)/3900 if faworyt == slownik[team1] else prob1 + np.sqrt(a)/4450 + np.sqrt(b)/5700
            pr2 = prob2 + np.sqrt(a)/5700 + np.sqrt(b)/4450 if faworyt == slownik[team1] else prob2 + np.sqrt(a)/3900 + np.sqrt(b)/2950
        elif roznica < 55:
            pr1 = prob1 + np.sqrt(a)/2500 + np.sqrt(b)/6800 if faworyt == slownik[team1] else prob1 + np.sqrt(a)/5200 + np.sqrt(b)/8300
            pr2 = prob2 + np.sqrt(a)/8300 + np.sqrt(b)/5200 if faworyt == slownik[team1] else prob2 + np.sqrt(a)/6800 + np.sqrt(b)/2500
        elif roznica < 70:
            pr1 = prob1 + a/2600 + b/7700 if faworyt == slownik[team1] else prob1 + a/5400 + b/9100
            pr2 = prob2 + a/9100 + b/5400 if faworyt == slownik[team1] else prob2 + a/7000 + b/2600
        else:
            pr1 = prob1 + a/3000 + b/7800 if faworyt == slownik[team1] else prob1 + a/6000 + b/10800
            pr2 = prob2 + a/10800 + b/6000 if faworyt == slownik[team1] else prob2 + a/7800 + b/3000

        if i == 90:
            mnoznik = 3.0 if abs(a - b) < 2 else 1.2
            pr1 *= mnoznik
            pr2 *= mnoznik
        if i >= 91:
            pr1 /= 2
            pr2 /= 2

        skrrt = np.array([pr1 / (pr1 + pr2), pr2 / (pr1 + pr2)])
        skrrt_normalized = skrrt / np.sum(skrrt)
        if skrrt_normalized[0] < skrrt_normalized[1]:
            skrrt_normalized[0] += 0.05
            skrrt_normalized[1] -= 0.05
        else:
            skrrt_normalized[0] -= 0.05
            skrrt_normalized[1] += 0.05

        czy_czerwo_dla_team1 = np.random.choice([0, 1], p=skrrt_normalized)

        if i < 26:
            p_cz = [0.9999, 0.0001] if abs(a - b) > 3 else [0.9997, 0.0003]
        elif i < 46:
            p_cz = [0.9998, 0.0002] if abs(a - b) > 3 else [0.9996, 0.0004]
        elif i < 74:
            p_cz = [0.9997, 0.0003] if abs(a - b) > 3 else [0.9993, 0.0007]
        else:
            p_cz = [0.9996, 0.0004] if abs(a - b) > 3 else [0.999, 0.001]

        if np.random.choice([0, 1], p=p_cz) > 0:
            if czy_czerwo_dla_team1 > 0:
                czerw1 = 1
            else:
                czerw2 = 1

        if czerw1 == 1:
            czerwona1 += 1
            wydarzenia.append(f"- **{i}'** 🟥 Czerwona kartka dla **{team1}**!")
            if np.random.choice([0, 1], p=[0.72, 0.28]) > 0:
                strzaly2 += 1
                xg2 += 0.76
                if np.random.choice([0, 1], p=[0.26, 0.74]) > 0:
                    b += 1
                    celne2 += 1
                    strzelec = wylosuj_strzelca(kadra2)
                    strzelcy2.append(f"⚽ {strzelec} {i}' (k.)")
                    wydarzenia.append(f"- **{i}'** ⚽ **GOL z rzutu karnego!** **{strzelec}** ({team2}) – {a}:{b}")

                else:
                    wydarzenia.append(f"- **{i}'** ❌ Niewykorzystany rzut karny przez **{team2}**!")

        if czerw2 == 1:
            czerwona2 += 1
            wydarzenia.append(f"- **{i}'** 🟥 Czerwona kartka dla **{team2}**!")
            if np.random.choice([0, 1], p=[0.72, 0.28]) > 0:
                strzaly1 += 1
                xg1 += 0.76
                if np.random.choice([0, 1], p=[0.26, 0.74]) > 0:
                    a += 1
                    celne1 += 1
                    strzelec = wylosuj_strzelca(kadra1)
                    strzelcy1.append(f"⚽ {strzelec} {i}' (k.)")
                    wydarzenia.append(f"- **{i}'** ⚽ **GOL z rzutu karnego!** **{strzelec}** ({team1}) – {a}:{b}")

                else:
                    wydarzenia.append(f"- **{i}'** ❌ Niewykorzystany rzut karny przez **{team1}**!")

        if czerwona1 > 0:
            pr1 *= 0.5 / czerwona1
            pr2 *= 2 * czerwona1
        if czerwona2 > 0:
            pr1 *= 2 * czerwona2
            pr2 *= 0.5 / czerwona2

        gol1 = np.random.choice([0, 1], p=[1 - min(pr1, 0.99), min(pr1, 0.99)])
        gol2 = np.random.choice([0, 1], p=[1 - min(pr2, 0.99), min(pr2, 0.99)])

        # Aktualizacja statystyk minutowych (posiadanie zależne od taktyki i klasy, strzały,      	dynamiczne xG)
        sila_pos1 = (slownik[team1] + 25) * inicjatywa1 * (0.75 ** czerwona1)
        sila_pos2 = (slownik[team2] + 25) * inicjatywa2 * (0.75 ** czerwona2)
        udzial1 = sila_pos1 / (sila_pos1 + sila_pos2)

        losowa_zmiana = np.random.normal(0, 0.14)
        chwilowe_pos1 = np.clip(0.5 + (udzial1 - 0.5) * 0.85 + losowa_zmiana, 0.15, 0.85)
        posiadanie_suma1 += chwilowe_pos1
        posiadanie_suma2 += (1.0 - chwilowe_pos1)

        if gol1 == 1:
            a += 1
            strzaly1 += 1
            celne1 += 1
            strzelec = wylosuj_strzelca(kadra1)
            if np.random.choice([0, 1], p=[0.92, 0.08]) == 1:
                xg1 += 0.76
                strzelcy1.append(f"⚽ {strzelec} {i}' (k.)")
                wydarzenia.append(f"- **{i}'** ⚽ **GOL z rzutu karnego!** **{strzelec}** ({team1}) – {a}:{b}")
            else:
                xg1 += np.random.uniform(0.18, 0.76)
                strzelcy1.append(f"⚽ {strzelec} {i}'")
                wydarzenia.append(f"- **{i}'** ⚽ **GOOOL! {strzelec}** ({team1}) – {a}:{b}")
        elif gol2 == 1:
            b += 1
            strzaly2 += 1
            celne2 += 1
            strzelec = wylosuj_strzelca(kadra2)
            if np.random.choice([0, 1], p=[0.92, 0.08]) == 1:
                xg2 += 0.76
                strzelcy2.append(f"⚽ {strzelec} {i}' (k.)")
                wydarzenia.append(f"- **{i}'** ⚽ **GOL z rzutu karnego!** **{strzelec}** ({team2}) – {a}:{b}")
            else:
                xg2 += np.random.uniform(0.18, 0.76)
                strzelcy2.append(f"⚽ {strzelec} {i}'")
                wydarzenia.append(f"- **{i}'** ⚽ **GOOOL! {strzelec}** ({team2}) – {a}:{b}")
        else:

            p_karny_pudlo = [0.9996, 0.0004] if i != 90 else [0.9976, 0.0024]
            if np.random.choice([0, 1], p=p_karny_pudlo) == 1:
                skrrt_k = np.array([pr2 / (pr1 + pr2), pr1 / (pr1 + pr2)])
                if np.random.choice([0, 1], p=skrrt_k / np.sum(skrrt_k)) == 1:
                    strzaly1 += 1
                    xg1 += 0.76
                    wydarzenia.append(f"- **{i}'** ❌ Niewykorzystany rzut karny przez **{team1}**!")
                else:
                    strzaly2 += 1
                    xg2 += 0.76
                    wydarzenia.append(f"- **{i}'** ❌ Niewykorzystany rzut karny przez **{team2}**!")

        # Strzały bez gola – zależne od taktyki i posiadania (All Out Attack = dużo prób, Autobus rywala = niższe xG)
        szansa_strzal1 = min((pr1 / obrona2) * inicjatywa1 * 6, 0.85)
        if gol1 == 0 and np.random.rand() < szansa_strzal1:
            strzaly1 += 1
            if np.random.rand() < 0.27 * obrona2:
                celne1 += 1
                xg1 += np.random.uniform(0.08, 0.32) * obrona2
            else:
                xg1 += np.random.uniform(0.02, 0.12) * obrona2

        szansa_strzal2 = min((pr2 / obrona1) * inicjatywa2 * 6, 0.85)
        if gol2 == 0 and np.random.rand() < szansa_strzal2:
            strzaly2 += 1
            if np.random.rand() < 0.27 * obrona1:
                celne2 += 1
                xg2 += np.random.uniform(0.08, 0.32) * obrona1
            else:
                xg2 += np.random.uniform(0.02, 0.12) * obrona1


        odswiez_widok(f"{i}'")
        if opoznienie > 0:
            time.sleep(opoznienie)

        if i == 45:
            p_dol_1 = [0.005, 0.009, 0.119, 0.20, 0.21, 0.20, 0.08, 0.05, 0.04, 0.03, 0.02, 0.02, 0.014, 0.002, 0.001]
            dol_1 = int(np.random.choice(np.arange(0, 15), p=p_dol_1) / (abs(a - b) + 1)) + np.random.choice([0, 1, 2])
            pr1, pr2 = symuluj_doliczony_czas(45, dol_1, pr1, pr2)
            wydarzenia.append("- **45'** 🔔 *Koniec pierwszej połowy*")

        elif i == 90:
            p_dol_2 = [0.001, 0.003, 0.016, 0.05, 0.10, 0.17, 0.16, 0.13, 0.11, 0.095, 0.045, 0.04, 0.03, 0.02, 0.011, 0.007, 0.004, 0.002, 0.002, 0.001, 0.001, 0.001, 0.001]
            dol_2 = int(np.random.choice(np.arange(0, 23), p=p_dol_2) / (abs(a - b) + 1)) + np.random.choice([0, 1, 2])
            pr1, pr2 = symuluj_doliczony_czas(90, dol_2, pr1, pr2)
            if a == b and czy_dogrywka:
                wydarzenia.append("- **90'** ⚖️ *Remis! Rozpoczynamy dogrywkę.*")
            else:
                break

        elif i == 105:
            p_dol_3 = [0.02, 0.22, 0.38, 0.238, 0.07, 0.03, 0.021, 0.011, 0.005, 0.003, 0.002]
            dol_3 = int(np.random.choice(np.arange(0, 11), p=p_dol_3) / (abs(a - b) + 1)) + np.random.choice([0, 1, 2])
            pr1, pr2 = symuluj_doliczony_czas(105, dol_3, pr1, pr2)
            wydarzenia.append("- **105'** 🔄 *Zmiana stron w dogrywce*")

        elif i == 120:
            p_dol_4 = [0.001, 0.06, 0.13, 0.18, 0.25, 0.178, 0.11, 0.05, 0.019, 0.01, 0.005, 0.003, 0.002, 0.001, 0.001]
            dol_4 = int(np.random.choice(np.arange(0, 15), p=p_dol_4) / (abs(a - b) + 1)) + np.random.choice([0, 1, 2])
            pr1, pr2 = symuluj_doliczony_czas(120, dol_4, pr1, pr2)

    # Koniec spotkania lub seria rzutów karnych
    wynik_karnych_tekst = ""
    if a == b and czy_dogrywka:
        wydarzenia.append("- **120'** 🎯 *Remis po dogrywce! Rozpoczynamy konkurs rzutów karnych.*")
        odswiez_widok("KARNE", "🎯 Konkurs rzutów karnych!")
        if opoznienie > 0:
            time.sleep(opoznienie * 3)

        k1, k2 = 0, 0
        szansa_k1 = min(max(0.76 + (slownik[team1] - 50) / 1500, 0.65), 0.85)
        szansa_k2 = min(max(0.76 + (slownik[team2] - 50) / 1500, 0.65), 0.85)

        for kolejka in range(1, 6):
            if np.random.rand() < szansa_k1:
                k1 += 1
                wydarzenia.append(f"- **Karne ({kolejka}. seria)** ✅ **{team1}** trafia! (karne: **{k1}:{k2}**)")
            else:
                wydarzenia.append(f"- **Karne ({kolejka}. seria)** ❌ **{team1}** pudłuje! (karne: **{k1}:{k2}**)")
            odswiez_widok(f"KARNE ({k1}:{k2})", f"Seria rzutów karnych – {kolejka}. kolejka")
            if opoznienie > 0:
                time.sleep(opoznienie * 4)

            if k1 - k2 > (5 - kolejka + 1) or k2 - k1 > (5 - kolejka):
                break

            if np.random.rand() < szansa_k2:
                k2 += 1
                wydarzenia.append(f"- **Karne ({kolejka}. seria)** ✅ **{team2}** trafia! (karne: **{k1}:{k2}**)")
            else:
                wydarzenia.append(f"- **Karne ({kolejka}. seria)** ❌ **{team2}** pudłuje! (karne: **{k1}:{k2}**)")
            odswiez_widok(f"KARNE ({k1}:{k2})", f"Seria rzutów karnych – {kolejka}. kolejka")
            if opoznienie > 0:
                time.sleep(opoznienie * 4)

            if abs(k1 - k2) > (5 - kolejka):
                break

        kolejka = 6

        while k1 == k2:
            gol_k1 = np.random.rand() < szansa_k1
            if gol_k1:
                k1 += 1
                wydarzenia.append(f"- **Karne ({kolejka}. seria – nagła śmierć)** ✅ **{team1}** trafia! (karne: **{k1}:{k2}**)")
            else:
                wydarzenia.append(f"- **Karne ({kolejka}. seria – nagła śmierć)** ❌ **{team1}** pudłuje! (karne: **{k1}:{k2}**)")
            odswiez_widok(f"KARNE ({k1}:{k2})", f"Nagła śmierć – {kolejka}. kolejka")
            if opoznienie > 0:
                time.sleep(opoznienie * 4)

            gol_k2 = np.random.rand() < szansa_k2
            if gol_k2:
                k2 += 1
                wydarzenia.append(f"- **Karne ({kolejka}. seria – nagła śmierć)** ✅ **{team2}** trafia! (karne: **{k1}:{k2}**)")
            else:
                wydarzenia.append(f"- **Karne ({kolejka}. seria – nagła śmierć)** ❌ **{team2}** pudłuje! (karne: **{k1}:{k2}**)")
            odswiez_widok(f"KARNE ({k1}:{k2})", f"Nagła śmierć – {kolejka}. kolejka")
            if opoznienie > 0:
                time.sleep(opoznienie * 4)

            kolejka += 1

        zwyciezca_karnych = team1 if k1 > k2 else team2
        wynik_karnych_tekst = f" (k. {k1}:{k2} dla {zwyciezca_karnych})"
        wydarzenia.append(f"- **KONIEC** 🏆 **{zwyciezca_karnych}** wygrywa serię rzutów karnych **{k1}:{k2}**!")

    odswiez_widok("KONIEC", "🏁 Mecz zakończony!")
    status_placeholder.success(f"🏁 Koniec meczu! Wynik końcowy: **{team1} {a} : {b} {team2}{wynik_karnych_tekst}**")

    if not wydarzenia:
        wydarzenia_placeholder.write("Brak kluczowych wydarzeń (bramek i kartek) w tym spotkaniu.")

    # Tabela statystyk pomeczowych z wizualnymi paskami postępu
    pos1 = int(round((posiadanie_suma1 / (posiadanie_suma1 + posiadanie_suma2)) * 100))
    pos2 = 100 - pos1

    st.subheader("📊 Statystyki meczu")
    stat_dane = [
        ("Oczekiwane gole (xG)", f"{xg1:.2f}", f"{xg2:.2f}", xg1, xg2),
        ("Posiadanie piłki", f"{pos1}%", f"{pos2}%", float(pos1), float(pos2)),
        ("Strzały ogółem", str(strzaly1), str(strzaly2), float(strzaly1), float(strzaly2)),
        ("Strzały celne", str(celne1), str(celne2), float(celne1), float(celne2)),
        ("Czerwone kartki", str(czerwona1), str(czerwona2), float(czerwona1), float(czerwona2)),
    ]

    for nazwa_stat, tekst1, tekst2, num1, num2 in stat_dane:
        suma = num1 + num2
        proc1 = (num1 / suma * 100) if suma > 0 else 50.0
        proc2 = 100.0 - proc1

        c1, c2, c3 = st.columns([1, 2, 1])
        c1.markdown(f"<p style='text-align: center; font-weight: bold; margin-bottom: 2px;'>{tekst1}</p>", unsafe_allow_html=True)
        c2.markdown(f"<p style='text-align: center; color: gray; margin-bottom: 2px;'>{nazwa_stat}</p>", unsafe_allow_html=True)
        c3.markdown(f"<p style='text-align: center; font-weight: bold; margin-bottom: 2px;'>{tekst2}</p>", unsafe_allow_html=True)

        pasek_html = f"""
        <div style="display: flex; width: 100%; height: 8px; background-color: #e0e0e0; border-radius: 4px; overflow: hidden; margin-bottom: 14px;">
            <div style="width: {proc1:.1f}%; background-color: #1f77b4; border-right: 2px solid white;"></div>
            <div style="width: {proc2:.1f}%; background-color: #ff4b4b;"></div>
        </div>
        """
        st.markdown(pasek_html, unsafe_allow_html=True)




    with st.expander("📊 Zaawansowane statystyki modelu"):
        col_s1, col_s2 = st.columns(2)
        col_s1.metric(f"{team1} – szansa na gola/min (start)", f"{prob1:.2%}")
        col_s1.metric(f"{team1} – szansa na gola/min (koniec)", f"{pr1:.2%}")
        col_s2.metric(f"{team2} – szansa na gola/min (start)", f"{prob2:.2%}")
        col_s2.metric(f"{team2} – szansa na gola/min (koniec)", f"{pr2:.2%}")



