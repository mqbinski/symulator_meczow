import streamlit as st
import numpy as np
import time

# Konfiguracja strony
st.set_page_config(page_title="Symulator Meczu Piłkarskiego", page_icon="⚽", layout="centered")

# Słownik siły gry drużyn (od 0 do 100)
SLOWNIK_DRUZYN = dict(
    # Europa
    SPA=82.0, FRA=85.9, GER=75.5, POR=73.7, HOL=75.6, ENG=82.5, BELG=75.7, ITA=66.5,
    AUST=63.6, CHO=67.4, SWI=65.1, DEN=57.4, UKR=54.0, TUR=59.0, CZE=48.6, POL=52.8,
    HUN=52.5, SZK=52.3, NOR=76.9, SER=52.7, RUS=51.4, WAL=49.7, SWE=54.9, SLOA=49.4,
    SLOE=50.1, IRL=46.9, ALB=46.5, RUM=48.8, FIN=44.4, IRLN=45.4, BIH=53.7, ISL=44.5,
    MAC=46.3, CZA=44.6, KOSO=47.2, GRU=46.1, GRE=41.7, BUL=39.8, ARM=35.9, KAZ=35.0,
    BIA=25.7, AZE=30.3, EST=26.6, LIT=25.5, ŁOT=24.1, CYP=25.9, MOŁ=25.4, LUX=17.6,
    MAL=16.6, FAR=19.0, LIE=5.9, AND=4.1, GIB=2.2, SNM=0.0,
    # Ameryka Południowa
    ARG=80.8, BRA=76.6, URU=58.3, COL=66.8, CHIL=52.3, ECU=55.4, WEN=51.0, PER=49.0,
    PAR=52.4, BOL=44.0,
    # Ameryka Północna
    CAN=62.6, USA=66.3, MEX=64.6, KOST=48.0, PAN=45.3, GWAT=44.3, HON=43.4, SALV=42.7,
    JAM=40.6,
    # Afryka
    MAR=74.0, NIG=49.5, SEN=72.0, TUN=47.0, ALG=48.9, KAM=45.4, DRK=44.3, GHA=47.0,
    EGI=47.7, WKS=46.4, RPA=44.3, WYSPZP=39.3,
    # Azja
    JPN=57.0, IRN=53.3, ARB=46.3, KRPD=51.0, IZR=46.7, IRK=47.0, AUSL=50.0, NZL=44.7,
    UZB=45.2, JORD=45.1, QAT=41.0, KRPŁN=41.0,
    # Liga angielska
    MCI=91.3, LIV=92.5, CHE=85.8, ARS=95.4, TOT=81.7, MUN=75.5, WHU=64.6, CP=77.4,
    WOL=60.9, LEE=62.1, NOT=66.0, LEI=55.8, EVE=70.0, BOU=76.7, SOU=57.9, AVL=74.0,
    FUL=70.8, BRE=67.1, BRI=70.7, NEW=80.8, IPS=58.6, BUR=60.7, LUT=56.6, MID=56.1,
    WBA=55.3, NORW=55.0, HUL=54.3, SHU=54.1, SWA=53.3, STO=52.4, WAT=52.1, SUN=64.1,
    # Liga polska
    LEG=59.4, LPO=59.7, RAK=59.3, JAG=60.0, POG=57.1, ŚLĄ=54.7, GÓR=55.4, PIA=54.7,
    CRA=54.2, LUB=54.8,
    # Liga niemiecka
    BAY=89.7, DOR=82.0, BAYL=93.3, RBL=81.6, STU=82.9, EIN=70.1, HOF=69.3, MAI=68.9,
    FRE=68.1, WER=66.7, WOLF=63.7, GLAD=63.2, UNIO=62.4, AUG=61.3, KOLN=59.6, HAM=57.6,
    HER=54.5, SCH=53.7,
    # Liga francuska
    PSG=92.0, NIC=72.5, MON=79.5, LIL=77.2, LEN=75.0, MARS=73.7, LYO=72.2, BRES=71.9,
    REN=71.6, TOU=65.5, GEN=63.4, REI=62.9,
    # Liga portugalska
    BEN=79.3, SPO=83.8, PORT=80.6, BRAG=67.3,
    # Liga hiszpańska
    REA=95.6, BAR=88.8, VIL=76.8, SEV=68.7, ATLM=82.3, GIR=81.0, REAS=80.3, ATLB=78.9,
    BETI=71.3, VIGO=66.5, VAL=65.7, GET=62.5, ESP=56.4, GRA=55.9,
    # Liga włoska
    JUV=83.3, ACM=82.1, INT=94.2, NAP=77.9, ATA=84.7, ROM=81.2, FIO=75.7, BOLO=81.6,
    LAZ=80.2, TOR=74.0, MONZ=65.3, UDI=63.0,
    # Pozostałe ligi
    ROY=72.2, GENT=64.1, ANDE=67.9, BRU=78.3, USG=73.4, GENK=59.9, FEY=76.3, ALK=58.7,
    PSV=80.1, TWE=61.0, AJA=59.0, BAS=66.6, PANA=58.0, OLYPIR=67.1, FEN=74.6, GAL=74.3,
    BES=55.2, ALHI=72.9, ALN=62.8, SLA=69.5, SPAR=68.3, VIK=58.9, RBSAL=68.5, GRAZ=66.1,
    ZAG=67.5, BODO=66.9, MOL=58.1, MALM=58.1, APO=58.0, KOP=66.3, MACC=65.9, CEL=65.1,
    RAN=62.7, MIAMI=57.9, BASE=53.6
)

# Nagłówek strony
st.title("⚽ Symulator Meczu Piłkarskiego")
st.markdown("Wybierz drużyny w panelu po lewej stronie, ustaw warunki i kliknij **Rozpocznij mecz**.")

# Panel boczny
with st.sidebar:
    st.header("⚙️ Ustawienia meczu")
    lista_druzyn = sorted(list(SLOWNIK_DRUZYN.keys()))

    team1 = st.selectbox("Drużyna gospodarzy", lista_druzyn, index=lista_druzyn.index("FRA"))
    team2 = st.selectbox("Drużyna gości", lista_druzyn, index=lista_druzyn.index("ENG"))

    st.caption(f"Siła drużyn: **{team1}** ({SLOWNIK_DRUZYN[team1]}) vs **{team2}** ({SLOWNIK_DRUZYN[team2]})")


    style_gry = {
        "1. Autobus 🚌": (0.65, 0.65),
        "2. Defensywny 🛡️": (0.85, 0.85),
        "3. Zrównoważony ⚖️": (1.00, 1.00),
        "4. Ofensywny ⚔️": (1.20, 1.20),
        "5. All Out Attack 🔥": (1.45, 1.45)
    }
    styl1 = st.selectbox(f"Taktyka: {team1}", list(style_gry.keys()), index=2)
    styl2 = st.selectbox(f"Taktyka: {team2}", list(style_gry.keys()), index=2)


    czy_gospodarz = st.checkbox("Przewaga własnego stadionu (kibice gospodarzy)", value=True)
    czy_dogrywka = st.checkbox("Dogrywka w przypadku remisu po 90 min.", value=False)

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
    atak1, obrona1 = style_gry[styl1]
    atak2, obrona2 = style_gry[styl2]

    prob1 = prob1 * atak1 * obrona2
    prob2 = prob2 * atak2 * obrona1

    prob1 = max(prob1, 0.0003)
    prob2 = max(prob2, 0.0003)

    a, b = 0, 0
    czerwona1, czerwona2 = 0, 0
    wydarzenia = []

    tablica_placeholder = st.empty()
    status_placeholder = st.empty()
    st.subheader("📋 Przebieg meczu")
    wydarzenia_placeholder = st.empty()

    def odswiez_widok(minuta_tekst, status_tekst="Mecz w toku..."):
        with tablica_placeholder.container():
            col1, col2, col3 = st.columns([2, 1, 2])
            col1.markdown(f"<h2 style='text-align: center;'>{team1}</h2>", unsafe_allow_html=True)
            col2.markdown(
                f"<h1 style='text-align: center; color: #1f77b4;'>{a} : {b}</h1>"
                f"<p style='text-align: center;'>⏱️ {minuta_tekst}</p>",
                unsafe_allow_html=True
            )
            col3.markdown(f"<h2 style='text-align: center;'>{team2}</h2>", unsafe_allow_html=True)
        status_placeholder.info(status_tekst)
        if wydarzenia:
            wydarzenia_placeholder.markdown("\n".join(wydarzenia[::-1]))

    def symuluj_doliczony_czas(bazowa_minuta, liczba_minut, pr1, pr2):
        global a, b, czerwona1, czerwona2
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
                    if np.random.choice([0, 1], p=[0.2, 0.8]) > 0:
                        b += 1
                        wydarzenia.append(f"- **{etykieta}** ⚽ **GOL z rzutu karnego!** Strzela **{team2}** ({a}:{b})")
                    else:
                        wydarzenia.append(f"- **{etykieta}** ❌ Niewykorzystany rzut karny przez **{team2}**!")

            if czerw2 == 1:
                czerwona2 += 1
                wydarzenia.append(f"- **{etykieta}** 🟥 Czerwona kartka dla **{team2}**!")
                if np.random.choice([0, 1], p=[0.8, 0.2]) > 0:
                    if np.random.choice([0, 1], p=[0.2, 0.8]) > 0:
                        a += 1
                        wydarzenia.append(f"- **{etykieta}** ⚽ **GOL z rzutu karnego!** Strzela **{team1}** ({a}:{b})")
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
                if np.random.choice([0, 1], p=[0.92, 0.08]) == 1:
                    wydarzenia.append(f"- **{etykieta}** ⚽ **GOL z rzutu karnego!** **{team1}** ({a}:{b})")
                else:
                    wydarzenia.append(f"- **{etykieta}** ⚽ **GOOOL!** Trafienie dla **{team1}** ({a}:{b})")
            if gol2 == 1:
                b += 1
                if np.random.choice([0, 1], p=[0.92, 0.08]) == 1:
                    wydarzenia.append(f"- **{etykieta}** ⚽ **GOL z rzutu karnego!** **{team2}** ({a}:{b})")
                else:
                    wydarzenia.append(f"- **{etykieta}** ⚽ **GOOOL!** Trafienie dla **{team2}** ({a}:{b})")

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
                if np.random.choice([0, 1], p=[0.26, 0.74]) > 0:
                    b += 1
                    wydarzenia.append(f"- **{i}'** ⚽ **GOL z rzutu karnego!** Strzela **{team2}** ({a}:{b})")
                else:
                    wydarzenia.append(f"- **{i}'** ❌ Niewykorzystany rzut karny przez **{team2}**!")

        if czerw2 == 1:
            czerwona2 += 1
            wydarzenia.append(f"- **{i}'** 🟥 Czerwona kartka dla **{team2}**!")
            if np.random.choice([0, 1], p=[0.72, 0.28]) > 0:
                if np.random.choice([0, 1], p=[0.26, 0.74]) > 0:
                    a += 1
                    wydarzenia.append(f"- **{i}'** ⚽ **GOL z rzutu karnego!** Strzela **{team1}** ({a}:{b})")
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

        if gol1 == 1:
            a += 1
            if np.random.choice([0, 1], p=[0.92, 0.08]) == 1:
                wydarzenia.append(f"- **{i}'** ⚽ **GOL z rzutu karnego!** **{team1}** ({a}:{b})")
            else:
                wydarzenia.append(f"- **{i}'** ⚽ **GOOOL!** Trafienie dla **{team1}** ({a}:{b})")
        elif gol2 == 1:
            b += 1
            if np.random.choice([0, 1], p=[0.92, 0.08]) == 1:
                wydarzenia.append(f"- **{i}'** ⚽ **GOL z rzutu karnego!** **{team2}** ({a}:{b})")
            else:
                wydarzenia.append(f"- **{i}'** ⚽ **GOOOL!** Trafienie dla **{team2}** ({a}:{b})")
        else:
            p_karny_pudlo = [0.9996, 0.0004] if i != 90 else [0.9976, 0.0024]
            if np.random.choice([0, 1], p=p_karny_pudlo) == 1:
                skrrt_k = np.array([pr2 / (pr1 + pr2), pr1 / (pr1 + pr2)])
                if np.random.choice([0, 1], p=skrrt_k / np.sum(skrrt_k)) == 1:
                    wydarzenia.append(f"- **{i}'** ❌ Niewykorzystany rzut karny przez **{team1}**!")
                else:
                    wydarzenia.append(f"- **{i}'** ❌ Niewykorzystany rzut karny przez **{team2}**!")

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
        # Szansa na trafienie karnego (bazowo 76% + lekka korekta za siłę drużyny)
        szansa_k1 = min(max(0.76 + (slownik[team1] - 50) / 1500, 0.65), 0.85)
        szansa_k2 = min(max(0.76 + (slownik[team2] - 50) / 1500, 0.65), 0.85)

        # Pierwsze 5 kolejek
        for kolejka in range(1, 6):
            # Strzał drużyny 1
            if np.random.rand() < szansa_k1:
                k1 += 1
                wydarzenia.append(f"- **Karne ({kolejka}. seria)** ✅ **{team1}** trafia! (karne: **{k1}:{k2}**)")
            else:
                wydarzenia.append(f"- **Karne ({kolejka}. seria)** ❌ **{team1}** pudłuje! (karne: **{k1}:{k2}**)")
            odswiez_widok(f"KARNE ({k1}:{k2})", f"Seria rzutów karnych – {kolejka}. kolejka")
            if opoznienie > 0:
                time.sleep(opoznienie * 4)

            # Sprawdzenie, czy wynik jest już matematycznie rozstrzygnięty przed strzałem team2
            pozostale_k1 = 5 - kolejka
            pozostale_k2 = 5 - kolejka + 1
            if k1 - k2 > pozostale_k2 or k2 - k1 > pozostale_k1:
                break

            # Strzał drużyny 2
            if np.random.rand() < szansa_k2:
                k2 += 1
                wydarzenia.append(f"- **Karne ({kolejka}. seria)** ✅ **{team2}** trafia! (karne: **{k1}:{k2}**)")
            else:
                wydarzenia.append(f"- **Karne ({kolejka}. seria)** ❌ **{team2}** pudłuje! (karne: **{k1}:{k2}**)")
            odswiez_widok(f"KARNE ({k1}:{k2})", f"Seria rzutów karnych – {kolejka}. kolejka")
            if opoznienie > 0:
                time.sleep(opoznienie * 4)

            # Sprawdzenie, czy wynik jest już matematycznie rozstrzygnięty po całej kolejce
            pozostale = 5 - kolejka
            if abs(k1 - k2) > pozostale:
                break

        # Nagła śmierć (jeśli po 5 kolejkach jest remis)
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

    with st.expander("📊 Zaawansowane statystyki modelu"):
        col_s1, col_s2 = st.columns(2)
        col_s1.metric(f"{team1} – szansa na gola/min (start)", f"{prob1:.2%}")
        col_s1.metric(f"{team1} – szansa na gola/min (koniec)", f"{pr1:.2%}")
        col_s2.metric(f"{team2} – szansa na gola/min (start)", f"{prob2:.2%}")
        col_s2.metric(f"{team2} – szansa na gola/min (koniec)", f"{pr2:.2%}")



