<div align="center">

# 📚 Schmarnpedia

**Wikipedia trifft auf künstliche Intelligenz – und dabei kommt garantiert Quatsch raus.**

Ein Terminal-Spiel, das aus echten Wikipedia-Artikeln lustige (und manchmal frei erfundene) Geschichten macht.

Entstanden im Team **Python of the Caribbean** 🏴‍☠️ bei unserem ersten Hackathon.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)
![Wikipedia](https://img.shields.io/badge/Wikipedia-API-000000?logo=wikipedia&logoColor=white)
![Status](https://img.shields.io/badge/Status-Hackathon--fertig-brightgreen)

</div>

---

## 💡 Die Idee

Schmarnpedia zieht sich zufällige Artikel aus der deutschen Wikipedia (inklusive Unterkategorien) und lässt eine KI daraus etwas Neues entstehen – wahlweise eine schräge Kurzgeschichte oder ein Ratespiel, bei dem ihr Fakt von Fake unterscheiden müsst.

## ✨ Modi

Beim Start erscheint ein Menü mit drei Optionen:

**1 · Lustige Geschichte**
Fünf zufällige Wikipedia-Kategorien werden gezogen und der KI übergeben. Diese verwebt daraus eine sarkastische Kurzgeschichte, die alle fünf Themen kreativ miteinander verbindet – inklusive Pointe am Schluss.

**2 · Fake or Real Ratespiel**
Ihr wählt eine von elf Kategorien (z. B. Physik, Sport, Verschwörungstheorie, …). Aus einem zufälligen Artikel daraus generiert die KI zwei kurze Geschichten im selben Ton – eine echte und eine frei erfundene. Ihr ratet, welche stimmt, und bekommt anschließend den echten Artikel verlinkt.

**3 · Beenden**
Beendet das Spiel.

## 🚀 Schnellstart

```bash
# 1. Repository klonen
git clone https://github.com/Soerenneumann1985/Schmarnpedia.git
cd Schmarnpedia

# 2. Abhängigkeiten installieren
pip install wikipedia-api openai python-dotenv requests

# 3. OpenAI API-Key hinterlegen
echo "OPENAI_API_KEY=dein-api-key" > .env

# 4. Los geht's
python main.py
```

## 🛠️ Tech-Stack

| Bereich | Technologie |
|---|---|
| Sprache | Python 3 |
| Datenquelle | Wikipedia-API (`wikipedia-api` + eigene Kategorie-Abfrage über `requests`) |
| KI-Anbindung | OpenAI API (`gpt-5-nano`) |
| Konfiguration | `python-dotenv` |
| Oberfläche | Terminal (CLI, mit farbiger Ausgabe & Ladeanimation) |

## 📁 Projektstruktur

## 👥 Team – Python of the Caribbean

| Name | Bereich |
|---|---|
| **Sören** | `main.py` · GitHub Master & Integration |
| **Jan** | Wikipedia-Anbindung |
| **Patrick** | KI / OpenAI-Anbindung |
| **Dirk** | Spiel-Logik |

## 📄 Lizenz

Der Code in diesem Projekt ist frei nutzbar (MIT-Lizenz, siehe LICENSE-Datei).

Die Themen für die Geschichten stammen von Wikipedia.
Wikipedia-Inhalte stehen unter der CC BY-SA 4.0 Lizenz:
https://creativecommons.org/licenses/by-sa/4.0/

---

<p align="center">Made with 🐍 und viel Kaffee beim Hackathon 2026</p>