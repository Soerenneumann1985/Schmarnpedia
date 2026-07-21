# 📚 Schmarnpedia

Ein kleines Python-Projekt, das aus zufälligen Wikipedia-Artikeln eine lustige KI-generierte Geschichte zaubert – plus ein Ratespiel, bei dem ihr Fakt und Fake auseinanderhalten müsst!

Entstanden im Team **"Python of the Carribean"** bei unserem ersten Hackathon 🏴‍☠️

## 💡 Die Idee

Schmarnpedia holt sich zufällige Artikel von Wikipedia (inkl. Unterkategorien) und lässt eine KI daraus Inhalte generieren. Aktuell gibt es zwei Modi:

- **Geschichten-Modus**: 5 zufällige Wikipedia-Artikel werden zu einer originellen, witzigen Kurzgeschichte verwoben, die alle Themen kreativ miteinander verbindet.
- **Fake or Real-Ratespiel**: Aus einem Wikipedia-Artikel entstehen zwei kurze Fassungen – eine echte und eine erfundene. Ihr müsst erraten, welche stimmt!

## 🚀 Wie starte ich das Projekt?

1. Repository klonen
   ```bash
   git clone https://github.com/Soerenneumann1985/Schmarnpedia.git
   cd Schmarnpedia
   ```

2. Abhängigkeiten installieren
   ```bash
   pip install wikipedia-api openai python-dotenv requests
   ```

3. OpenAI API-Key hinterlegen

   Eine `.env`-Datei im Projektordner anlegen mit:
   ```
   OPENAI_API_KEY=dein-api-key
   ```

4. Programm starten
   ```bash
   python main.py
   ```

   Es erscheint ein Menü, über das ihr zwischen Geschichten-Modus, Ratespiel und Beenden wählen könnt.

## 🛠️ Verwendete Technologien

- **Python**
- **Wikipedia API** (`wikipedia-api` + eigene Kategorie-Abfrage über `requests`) – für zufällige Artikel inkl. Unterkategorien
- **OpenAI API** (`openai`, Modell `gpt-5-nano`) – für die generierte Geschichte
- **python-dotenv** – zum Laden des API-Keys aus der `.env`-Datei

## 📁 Projektstruktur

- `main.py` – Menü und Programmstart
- `ai.py` – Generiert die Kurzgeschichte per OpenAI
- `api_von_wikipedia.py` – Holt zufällige Artikel aus Wikipedia-Kategorien
- `game.py` – Logik für das Fake or Real-Ratespiel

## 👥 Team

- Sören *(GitHub Master)*
- Patrick
- Jan
- Dirk

## 🚧 Projektstatus

Das Grundgerüst mit Menü, Geschichten-Modus und Ratespiel-Struktur steht. Die Anbindung des Ratespiel-Modus an echte Wikipedia-Artikel und KI-generierte Fake/Real-Texte ist noch in Arbeit (aktuell mit Platzhalterdaten). Als Nächstes geplant: echte Artikel- und KI-Anbindung für das Ratespiel fertigstellen.

## 📄 Lizenz

Noch nicht festgelegt.
