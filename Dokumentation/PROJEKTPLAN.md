# Schmarnpedia — Projektplan

**Rahmen:** Ein Hackathon-Tag
**Oberfläche:** CLI im Terminal

### Team

| # | Name | Paket | Datei |
|---|---|---|---|
| 1 | Sören | **A** | `main.py` |
| 2 | Patrick | **C** | `ai.py` |
| 3 | Jan | **B** | `wiki.py` |
| 4 | Dirk | **D** | `game.py` |

---

## 1. Was gebaut wird

Eine Terminal-Anwendung mit einem Startmenü und zwei Varianten.

```
=== SCHMARNPEDIA ===

1) Lustige Geschichte generieren
2) Fake-or-Fact spielen
3) Beenden

Deine Wahl: _
```

### Variante 1 — Lustige Geschichte

1. Der User gibt **fünf Begriffe** ein (z. B. „Kartoffel", „Mondlandung", „Jazz", …).
2. Zu jedem Begriff wird ein **passender Wikipedia-Artikel** gesucht.
3. Die fünf Artikel-Zusammenfassungen gehen an OpenAI.
4. Die KI schreibt **eine witzige Geschichte**, die alle fünf Themen verbindet.
5. Der User liest sie. Fertig — keine Interaktion danach.

### Variante 2 — Fake-or-Fact (Spiel)

1. Der User wählt aus **zehn vorgegebenen Kategorien** eine aus.
2. Aus dieser Kategorie wird ein **zufälliger Wikipedia-Artikel** gezogen.
3. Der Artikel geht an OpenAI. Die KI erzeugt **zwei Geschichten**:
   - eine **echte** (basiert auf dem Artikelinhalt)
   - eine **erfundene** (frei erfunden, aber plausibel)

   Beide sollen möglichst **skurril** klingen — genau das macht das Raten schwer.
4. Die beiden Geschichten werden in **zufälliger Reihenfolge** angezeigt.
5. Der User rät: „Welche ist echt — 1 oder 2?"
6. Auflösung + Anzeige des echten Artikels.

> **Wichtig für den Spielspaß:** Die echte Geschichte muss genauso schräg klingen wie die erfundene. Wenn die KI die echte nüchtern und die falsche wild schreibt, ist das Spiel sofort durchschaut. Das ist reine Prompt-Arbeit — dort steckt der eigentliche Aufwand von Variante 2.

---

## 2. Architektur — vier Dateien, vier Personen

Das ist die wichtigste Entscheidung des Projekts: **jeder arbeitet in seiner eigenen Datei.** So blockiert sich niemand und es gibt kaum Merge-Konflikte.

| Paket | Datei | Verantwortung | Zuständig |
|---|---|---|---|
| **A** | `main.py` | Menü, Programmablauf, alle `input()`/`print()` | **Sören** |
| **B** | `wiki.py` | Wikipedia-Zugriff (Suche + Kategorie-Zufall) | **Jan** |
| **C** | `ai.py` | OpenAI-Anbindung, beide Prompts | **Patrick** |
| **D** | `game.py` | Spiel-Logik, Kategorienliste, Auswertung | **Dirk** |

### Datenformat — ein Artikel ist immer ein Dict

Damit alle vier dieselbe Sprache sprechen:

```python
{
    "titel": "Kartoffel",
    "zusammenfassung": "Die Kartoffel ist eine Nutzpflanze aus der Familie …",
    "url": "https://de.wikipedia.org/wiki/Kartoffel"
}
```

### Schnittstellen (Contracts)

Diese Signaturen werden im Kickoff festgenagelt und **danach nicht mehr geändert.**

```python
# ---------- wiki.py  (Paket B) ----------
def suche_artikel(begriff: str) -> dict | None:
    """Sucht den besten Wikipedia-Treffer zu einem Begriff.
    Gibt None zurück, wenn nichts gefunden wurde."""

def zufalls_artikel_aus_kategorie(kategorie: str) -> dict | None:
    """Zieht einen zufälligen Artikel aus einer Wikipedia-Kategorie.
    'kategorie' ist der Name OHNE Präfix, z.B. 'Physik'."""


# ---------- ai.py  (Paket C) ----------
def erzeuge_lustige_geschichte(artikel: list[dict]) -> str:
    """Nimmt 5 Artikel, gibt eine fertige Geschichte als Text zurück."""

def erzeuge_wahr_und_falsch(artikel: dict) -> dict:
    """Nimmt 1 Artikel, gibt zwei Geschichten zurück:
    {"wahr": "...", "falsch": "..."}"""


# ---------- game.py  (Paket D) ----------
KATEGORIEN: list[str]          # genau 10 Stück

def kategorie_waehlen() -> str:
    """Zeigt die 10 Kategorien, liest die Wahl ein, gibt den Namen zurück."""

def runde_spielen() -> bool:
    """Spielt eine komplette Runde. True = richtig geraten."""


# ---------- main.py  (Paket A) ----------
def menue() -> None:
    """Hauptschleife: zeigt Menü, ruft Variante 1 oder 2 auf."""
```

---

## 3. Die wichtigste Regel: Mock First

**Zu Beginn schreibt niemand echten Code.** Jeder legt seine Datei an und gibt **Dummy-Daten** zurück:

```python
# wiki.py — erste Version, ein paar Zeilen
def suche_artikel(begriff: str) -> dict | None:
    return {
        "titel": f"Dummy-Artikel zu {begriff}",
        "zusammenfassung": "Hier steht später die echte Zusammenfassung.",
        "url": "https://de.wikipedia.org"
    }
```

Dann wird zusammengemerged. **Ergebnis: die App läuft von Anfang an komplett durch** — Menü, beide Varianten, Ausgabe. Nur eben mit Blödsinn drin.

Danach ersetzt jeder seinen Dummy durch die echte Logik, und zwar **unabhängig von den anderen**. Wenn gegen Ende jemand ausfällt oder ein Modul nicht fertig wird, habt ihr trotzdem eine vorführbare App.

> Der klassische Hackathon-Tod ist: alle bauen den ganzen Tag ihr Modul perfekt, kurz vor Schluss wird das erste Mal zusammengesteckt, nichts passt zusammen, und ihr präsentiert einen Stacktrace. Mock First verhindert genau das.

---

## 4. Ablauf in Phasen

Keine Uhrzeiten — aber die **Reihenfolge ist verbindlich**, besonders die beiden Integrationspunkte.

| Phase | Was passiert | Wer |
|---|---|---|
| **1 — Kickoff** | Pakete verteilen, Schnittstellen durchgehen, Repo aufsetzen, Branches anlegen, OpenAI-Key klären | alle |
| **2 — Mock-Runde** | Jeder committet sein Modul mit Dummy-Daten | alle |
| **3 — Integration #0** | App läuft end-to-end mit Fake-Daten | Sören |
| **4 — Implementierung** | Echte Logik, jeder in seiner Datei | alle |
| **5 — Integration #1** | Echte Daten, erster kompletter Durchlauf | Sören |
| **6 — Feinschliff** | Prompt-Tuning, Fehlerbehandlung, Ausgabe hübsch machen | alle |
| **7 — Integration #2** | Gemeinsames Testen, jeder spielt beide Varianten | alle |
| **8 — Abschluss** | README aktualisieren, Demo-Durchlauf üben | alle |
| **9 — Puffer** | Nichts Neues mehr bauen | alle |

Die Integrationspunkte (Phase 3, 5, 7) sind **feste Termine, keine Vorschläge**. Wer bis dahin nicht fertig ist, committet was er hat — Hauptsache es importiert sich sauber.

---

## 5. Arbeitspakete im Detail

Paket A liegt bei Sören, weil dort auch das Zusammenführen liegt und er laut README GitHub-Master ist.

### Paket A — `main.py` + Integration

**Zuständig: Sören**

- Menüschleife mit `input()`, Eingabe robust gegen Unsinn (Buchstabe statt Zahl, leere Eingabe)
- Variante 1 verdrahten: fünf Begriffe abfragen → `wiki.suche_artikel()` je Begriff → `ai.erzeuge_lustige_geschichte()` → ausgeben
- Variante 2 verdrahten: `game.runde_spielen()` aufrufen
- Ausgabe lesbar formatieren (Trennlinien, Zeilenumbrüche — im Terminal ist ein 300-Wörter-Block sonst eine Wand)
- **Merge-Verantwortung:** an den Integrationspunkten alle Branches zusammenführen
- Ladeanzeige, damit man während des API-Calls nicht auf ein totes Terminal starrt (`print("Denke nach ...")` reicht)

### Paket B — `wiki.py`

**Zuständig: Jan**

- `suche_artikel(begriff)`: `wiki.search(begriff, limit=1)` liefert Treffer
  ⚠️ **Achtung:** Die Suche gibt nur *Stubs* zurück (Titel, kein Text). Für die Zusammenfassung ist danach noch ein `wiki.page(titel)` nötig. Das sind **zwei API-Calls pro Begriff**, also zehn für Variante 1 — bitte früh testen, ob das schnell genug ist.
- `zufalls_artikel_aus_kategorie(kategorie)`: `wiki.page("Kategorie:" + kategorie).categorymembers` holen, Unterkategorien rausfiltern (`ns == 0`), dann `random.choice()`
- Sonderfälle abfangen: kein Treffer, leere Kategorie, Artikel ohne Zusammenfassung, Netzwerkfehler → sauber `None` zurückgeben, nicht crashen
- Zu kurze Artikel aussortieren (unter ~200 Zeichen taugt die Zusammenfassung nichts für die KI)
- Sprache auf `de` setzen (der Bestandscode steht teils auf `en`)

### Paket C — `ai.py`

**Zuständig: Patrick**

- OpenAI-Client aufsetzen, Key aus `os.environ["OPENAI_API_KEY"]`
- `erzeuge_lustige_geschichte(artikel)`: Prompt mit allen fünf Zusammenfassungen, max. 300 Wörter, Pointe am Schluss
- `erzeuge_wahr_und_falsch(artikel)`: **das schwierigere Stück.** Zwei Geschichten, beide skurril, gleicher Ton, gleiche Länge. Am einfachsten in *einem* Call erzeugen und mit einem klaren Trennmarker splitten:
  ```
  ===WAHR===
  ...
  ===FALSCH===
  ...
  ```
  Ein Call ist billiger, schneller und liefert automatisch einen einheitlichen Stil.
- **Ganz zu Beginn testen**, ob der API-Call überhaupt durchgeht — Key gültig, Modell verfügbar, Abrechnung aktiv. Wenn das erst kurz vor Schluss auffällt, ist der Tag gelaufen.
- Timeout und Fehlerbehandlung: kein Key, kein Guthaben, Netzwerk weg → verständliche Meldung statt Traceback

### Paket D — `game.py`

**Zuständig: Dirk**

- **Zehn Kategorien festlegen und einzeln prüfen**, dass sie auf der deutschen Wikipedia existieren und genug Artikel enthalten. Vorschlag zum Draufloslegen: Physik, Musik, Geschichte, Tiere, Sport, Essen und Trinken, Film, Astronomie, Erfindung, Mythologie
- `kategorie_waehlen()`: nummerierte Liste anzeigen, Eingabe validieren
- `runde_spielen()`: Artikel holen → KI-Geschichten holen → **Reihenfolge zufällig mischen** → anzeigen → Tipp einlesen → auswerten → auflösen mit Link zum echten Artikel
- Die Zuordnung „welche angezeigte Nummer war die echte" sauber mitführen — das ist die eine Stelle, an der sich schnell ein Bug einschleicht
- Falls Zeit bleibt: Punktezähler über mehrere Runden, „Nochmal spielen? (j/n)"

---

## 6. Zusammenarbeit — wie Übergabe und Abstimmung laufen

### Der Kickoff ist die wichtigste halbe Stunde

Setzt euch zu viert zusammen und geht **Abschnitt 2 gemeinsam durch**, Zeile für Zeile. Ziel ist nicht, dass alle den Plan gelesen haben — sondern dass jeder **laut sagt**, was seine Funktion bekommt und was sie zurückgibt.

Konkret: Jan sagt „`suche_artikel` kriegt einen String und gibt ein Dict mit `titel`, `zusammenfassung`, `url` — oder `None`." Sören bestätigt: „Ich rufe das fünfmal auf und gebe die Liste an Patrick weiter." Wenn dabei jemand stutzt, habt ihr gerade einen Bug gefunden, der euch sonst am Nachmittag drei Stunden gekostet hätte.

**Danach werden die Schnittstellen eingefroren.** Wer sie später ändern will, sagt es vorher in der Gruppe — nicht einfach committen.

### Übergabe passiert über Code, nicht über Gespräche

Das ist der Kernpunkt. Ihr übergebt euch **keine Arbeitsergebnisse** — ihr committet gegen einen vereinbarten Vertrag. Deshalb Mock First: Nach der Mock-Runde existieren alle vier Funktionen bereits und liefern etwas Sinnvolles. Ab da arbeitet jeder allein weiter, und niemand muss auf jemanden warten.

Der Unterschied in der Praxis:

| Ohne Mocks | Mit Mocks |
|---|---|
| Sören wartet auf Jan, bevor er das Menü testen kann | Sören testet sofort gegen Dummy-Artikel |
| Patrick weiß nicht, wie Artikel aussehen | Patrick sieht das echte Dict-Format ab der ersten Minute |
| Erste Integration ganz am Ende, alles bricht | Integration läuft von Anfang an durch |

### Kurze Sync-Runden statt Dauergespräch

An jedem Integrationspunkt (Phase 3, 5, 7) **drei Fragen, reihum, je zwei Sätze**:

1. Was läuft bei mir?
2. Wo hänge ich?
3. Brauche ich von jemandem etwas?

Nicht länger. Wer ein echtes Problem hat, klärt das danach zu zweit — nicht vor der ganzen Gruppe.

### Zu zweit ans schwierige Stück

Zwei Teile sind erfahrungsgemäß knifflig:

- **Der Fake-or-Fact-Prompt** (Patrick) — die echte und die erfundene Geschichte gleich skurril klingen zu lassen ist Ausprobieren, kein Runterschreiben.
- **Die Zuordnung im Spiel** (Dirk) — welche angezeigte Nummer war die echte? Da schleicht sich schnell ein Vertauscher ein.

Wenn einer der beiden festhängt: **setzt euch zu zweit an einen Rechner.** Zwei Leute an einem harten Problem sind schneller als zwei Leute an zwei halben Problemen.

### Wer blockiert ist, blockiert nicht lange

Feste Regel: **Wenn du nicht weiterkommst, sag es beim nächsten Sync — spätestens.** Nicht stillschweigend weiterprobieren. Bei einem Tag Laufzeit ist eine verlorene Stunde ein Achtel des Projekts.

Wenn du auf etwas von jemand anderem wartest: **nimm den Mock.** Du hast einen. Genau dafür ist er da.

### Umgang mit Änderungswünschen an fremdem Code

Passiert garantiert — Sören braucht in `wiki.py` plötzlich noch die Artikellänge. Richtig ist:

1. Sag es dem Owner (hier: Jan).
2. Jan ändert es und pusht.
3. Sören zieht sich den Stand.

**Falsch** ist, es schnell selbst reinzuschreiben. Das erzeugt genau die Merge-Konflikte, die der Modulschnitt verhindern soll.

### Was am Ende schiefgeht, wenn ihr es nicht macht

- **Kein Kickoff** → jeder baut ein anderes Datenformat, Integration scheitert
- **Keine Mocks** → alle warten aufeinander, erste Integration erst kurz vor Schluss
- **Kein fester Owner pro Datei** → Merge-Konflikte fressen den Nachmittag
- **Keine Syncs** → jemand hängt stundenlang fest, ohne dass es jemand merkt

---

## 7. Git-Workflow

Bei vier Leuten reicht das hier:

```bash
# einmalig, jeder für sich
git checkout -b feature/wiki      # bzw. feature/ai, feature/game, feature/main

# regelmäßig committen und pushen
git add wiki.py
git commit -m "Kategoriesuche implementiert"
git push -u origin feature/wiki
```

An den Integrationspunkten merged **Sören (Paket A)** alle Branches nach `master`. Danach holt sich jeder den neuen Stand:

```bash
git checkout master && git pull
git checkout feature/wiki && git merge master
```

**Zwei Regeln:**
1. Niemand außer Sören bearbeitet `main.py`. Wenn du dort etwas brauchst — sag Bescheid, ändere es nicht selbst.
2. Kein `git push --force` auf `master`. Nie.

---

## 8. Risiken und was zu tun ist

| Risiko | Auswirkung | Gegenmaßnahme |
|---|---|---|
| **OpenAI-Key fehlt oder ist leer** | Totalausfall beider Varianten | Direkt im Kickoff testen. Klären: wessen Key, wer zahlt, haben alle vier Zugriff? |
| Modell `gpt-5` nicht verfügbar | KI-Modul tot | Im selben Test mitprüfen, sonst auf ein verfügbares Modell wechseln |
| Wikipedia-Suche braucht 2 Calls pro Begriff | Variante 1 fühlt sich zäh an | Früh messen. Notfalls Ladeanzeige, oder Zusammenfassung kürzen |
| Kategorie liefert Unterkategorien statt Artikel | Spiel zieht Müll | Auf `ns == 0` filtern, alle 10 Kategorien vorab durchtesten |
| Echte Geschichte klingt zu seriös | Spiel ist zu leicht | Prompt-Tuning, explizit „beide gleich skurril" fordern |
| Merge-Chaos | Zeitverlust gegen Ende | Modul-Trennung einhalten, feste Integrationspunkte |
| Jemand fällt aus | Ein Modul fehlt | Mock First — die Dummy-Version läuft weiter |

### Altlasten im Bestandscode

Bevor ihr aufsetzt, kurz aufräumen — auf `origin/master` liegen zwei kaputte Stellen:

- **`ai.py`:** `topics = {}` ist ein leeres Dict, wird aber sofort mit `topics[0]` … `topics[4]` gelesen → `KeyError` beim Start
- **`api_von_wikipedia.py`:** `get_page_summary(pages)` greift auf ein undefiniertes `page` zu → `NameError`

Beides fällt weg, wenn ihr nach dem Modulschnitt oben neu aufteilt. Nicht reparieren, sondern in die neue Struktur überführen.

---

## 9. Wenn die Zeit knapp wird — Streichliste

In dieser Reihenfolge streichen, **von unten nach oben**:

| Priorität | Feature |
|---|---|
| 🔴 **Muss** | Menü, Variante 1 komplett |
| 🔴 **Muss** | Variante 2 komplett (eine Runde) |
| 🟡 Soll | Saubere Fehlerbehandlung überall |
| 🟡 Soll | Hübsche Ausgabe, Ladeanzeige |
| 🟢 Kann | Punktezähler über mehrere Runden |
| 🟢 Kann | „Nochmal spielen?"-Schleife |
| ⚪ Nice | Farben im Terminal, Highscore-Datei, Schwierigkeitsgrade |

**Variante 1 zuerst fertigstellen.** Sie ist deutlich einfacher (ein KI-Call, keine Spiellogik, keine Auswertung) und ist für sich genommen schon vorführbar. Variante 2 baut auf demselben Wikipedia- und KI-Code auf.

---

## 10. Definition of Done

Das Projekt ist erfolgreich, wenn:

- [ ] `python main.py` startet ohne Fehler
- [ ] Das Menü nimmt Eingaben an und reagiert auf Unsinn, ohne abzustürzen
- [ ] Variante 1 liefert aus fünf frei gewählten Begriffen eine lesbare, lustige Geschichte
- [ ] Variante 2 lässt eine Kategorie wählen, zeigt zwei Geschichten, nimmt einen Tipp entgegen und löst korrekt auf
- [ ] Kein Traceback bei fehlendem Netz, leerem Suchergebnis oder falscher Eingabe
- [ ] README beschreibt Installation und Start
- [ ] Alle vier haben die Demo einmal selbst durchgespielt
