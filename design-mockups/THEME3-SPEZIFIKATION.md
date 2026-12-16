# Design-Spezifikation: Farb-Theme 3 „Blau + Grün + Warm"

**Projekt:** Kreuzberg Ästhetik (kreuzberg-aesthetik.de)
**Zweck:** Diese Datei ist eine vollständige, eigenständige Arbeitsanleitung. Ein Implementierer (Mensch oder KI-Assistent) braucht außer dieser Datei und den Mockup-Bildern im selben Ordner nichts weiter.

## 1. Grundprinzip

Blau ist die Markenfarbe und übernimmt **nur noch** Marke und primäre Aktionen. Zwei zusätzliche Farbstämme entlasten es:

- **Grün** = Sekundäres: Sektions-Badges, Labels, sekundäre Buttons, Häkchen, Erfolgs-/Aktiv-Zustände.
- **Warm (Holz/Terrakotta)** = Akzente: Hover-Zustände, Trennlinien, die Longevity-Sektion, Illustrations-Akzente.

Faustregel: Auf einem Bildschirmabschnitt soll Blau nie mehr als ~60 % der farbigen Fläche stellen.

## 2. Farbwerte (CSS Custom Properties)

```css
:root {
  /* Marke / Primär */
  --brand-navy:        #1c3a72;  /* Logo, Headlines, Primär-Buttons */
  --brand-navy-footer: #1e3f86;  /* Kontakt-Footer */

  /* Grün (sekundär) */
  --green:             #2f6b38;  /* Badge-Text, Outline-Buttons */
  --green-pale:        #d8e9d6;  /* Badge-Füllung, Erfolgshintergrund */

  /* Warm (Akzent) */
  --warm-wood:         #b98a5a;  /* Trennlinien, Akzentlinien, Sockel */
  --warm-terracotta:   #c4703f;  /* Hover-Outline, Longevity-Badge */
  --warm-pale:         #f0dcc8;  /* Longevity-Füllung */

  /* Flächen */
  --bg-top:            #f2f4f8;  /* Seitenhintergrund, Verlauf oben */
  --bg-bottom:         #e6ebf3;  /* Seitenhintergrund, Verlauf unten */
  --header-top:        #eaeff8;  /* Header-Verlauf oben */
  --header-bottom:     #cdd9f2;  /* Header-Verlauf unten */
  --surface:           #ffffff;  /* Karten */
  --surface-border:    #e2e8f4;  /* Kartenrahmen */
}
```

## 3. Zuordnung pro Komponente

| Komponente | Vorher | Nachher (Theme 3) |
|---|---|---|
| Logo, Serif-Headlines | Dunkelblau | `--brand-navy` (unverändert) |
| Primär-Button („Behandlungen", „Zur Liste") | Dunkelblau | `--brand-navy`, weißer Text (unverändert) |
| Sekundär-Button („Kontakt", „Zum Chat") | Dunkelblau-Outline | Outline + Text in `--green` |
| Sektions-Badges („BEHANDLUNGEN", „KONTAKT") | teilweise blau/grün gemischt | konsequent `--green` auf `--green-pale` |
| Hover-/Aktiv-Zustand von Karten & Links | Blau-Aufhellung | 3px Outline in `--warm-terracotta` |
| Sektions-Trennlinien (Sanduhr-Motiv) | Blau | Sanduhr + Linie in `--warm-wood` |
| Kontakt-Footer | komplett `--brand-navy-footer` | Grundfarbe bleibt, aber oben eine 2–3px Linie in `--warm-wood` |
| Longevity-Sektion | Foto (Dahlie, Gegenlicht) | ersetzen (siehe Abschnitt 5) |
| Hintergrundverläufe | stark blau-stichig | neutraler: `--bg-top` → `--bg-bottom` |

**Ausdrücklich unverändert bleiben:** Logo, 3D-Polyeder-Haupt/Büste, Muskelatlas-Gruppenfarben (Blau `#7f97c9`, Rot `#d98a97`, Grün `#8fc7a2`), Serifenschrift für Headlines, Sanduhr-Motiv als solches.

## 4. Muskelatlas-Fixes

1. **Farbpunkte in den Dropdowns:** Jeder der drei Filter bekommt links einen 12–14px Farbpunkt in seiner Gruppenfarbe (`#7f97c9` / `#d98a97` / `#8fc7a2`) und optional eine Zählangabe („· 6") in derselben Farbe. Referenz: `atlas_dropdown_fix.png` (Vorher/Nachher).
2. **Muskel-Liste bereinigen:** Der Eintrag „Nasenwurzelmuskel" steht derzeit siebenmal hintereinander. Jeder Listeneintrag muss einen korrekten, eigenen Muskelnamen tragen (z. B. Procerus, Nasalis, Depressor septi …). Datenquelle prüfen statt Deduplizierung — vermutlich fehlen echte Namen pro Record.

## 5. Longevity-Sektion

Das Dahlien-Foto (starkes Gegenlicht, Stilbruch zu den 3D-Elementen) ersetzen durch eine ruhige Illustration im Designsystem:

- Motiv: abstrakte „Sonne" (Terrakotta-Kreis in `--warm-pale`-Halo) mit 1–2 warmen Bogenlinien, dazu ein dezentes Blattgrün-Element (`--green`/`--green-pale`).
- Badge „LONGEVITY" in `--warm-terracotta`, Button in `--warm-terracotta`-Outline.
- Kein Stockfoto, keine neuen Bildstile — Illustration wie der Muskelatlas.

## 6. Dark Mode

Der bestehende Dunkelmodus bleibt erhalten und bekommt dieselbe Rollenlogik:

```css
:root[data-theme="dark"] {
  --brand-navy:        #dfe8fb;  /* Textfarbe invertiert */
  --green:             #8fd9ae;
  --warm-wood:         #caa277;
  --bg-top:            #0e1c38;
  --bg-bottom:         #122549;
  --surface:           #182f58;
  --surface-border:    #24406e;
}
```

## 7. Prüfliste nach der Umsetzung

- [ ] Kein Bildschirmabschnitt wirkt mehr komplett blau (Palette-Feld 0 vs. 3 in `themes_overview.png` vergleichen).
- [ ] Alle Sektions-Badges sind grün, alle Hover-Zustände warm — kein Blau mehr in diesen Rollen.
- [ ] Header und Seitenhintergrund nutzen die neutraleren Verlaufswerte.
- [ ] Dropdowns im Muskelatlas zeigen Farbpunkte + Zähler.
- [ ] Keine doppelten Muskelnamen mehr in der Liste.
- [ ] Longevity-Karte zeigt die Warm-Illustration statt des Fotos.
- [ ] Dark Mode zeigt dieselben Rollen (grün = sekundär, warm = Akzent).
- [ ] Alle drei Sprachen (DE/EN/ES) übernehmen dieselben Werte.

## Referenzbilder (gleicher Ordner)

- `themes_overview.png` — alle 5 Varianten im Vergleich; Theme 3 ist Panel „3 · Blau + Grün + Warm (Empfehlung)"
- `theme3_angewendet.png` — Theme 3 angewendet auf Hero, Behandlungen, Longevity-Karte, Atlas + Kontakt
- `atlas_dropdown_fix.png` — Dropdown-Fix Vorher/Nachher
- `theme_0.png` … `theme_4.png` — Einzelpanels der Varianten
