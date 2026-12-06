<?php
/** Muskelatlas: Markup des Abschnitts (wird auf der Seite Behandlungen unter der Preisliste ausgegeben). */
if ( ! defined( 'ABSPATH' ) ) { exit; }
function ka_atlas() {
	?>
<section id="muskelatlas" class="atlas-sec" aria-labelledby="atlas-h2">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow">Muskelatlas</p>
      <h2 id="atlas-h2">Was bei welcher Behandlung entspannt wird</h2>
      <p>Wähle eine Behandlung. Die dabei behandelten Muskeln leuchten, alles andere tritt in den Hintergrund. Du kannst auch auf einen Muskel tippen.</p>
    </div>
<div id="kafix-mimik" lang="de" data-mode="light">
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
</defs></svg>

  <div class="kafix-layout">
    <div class="kafix-mobile-picker">
      <label for="kafix-select">Behandlung wählen</label>
      <select id="kafix-select"><option value="">Alle Behandlungen im Überblick</option></select>
    </div>
    <figure class="kafix-figure">
      <div class="kafix-tools"><div class="kafix-dev" hidden><label>Zeichenstil <select id="kafix-art-style"><option value="kontur">Feine Kontur</option><option value="flaeche">Farbflächen</option><option value="blau">Blaupause</option></select></label></div>
<div class="kafix-view" role="group" aria-label="Anzeige der Muskeln">
<div class="kafix-vrow"><span class="kafix-vlabel" id="kafix-l-t">Muskeln der Behandlungen</span><div class="kafix-seg" role="radiogroup" aria-labelledby="kafix-l-t" data-grp="t">
<button type="button" role="radio" aria-checked="true" data-v="all">Beide Seiten</button>
<button type="button" role="radio" aria-checked="false" data-v="half">Eine Seite</button>
<button type="button" role="radio" aria-checked="false" data-v="off">Aus</button>
</div></div>
<div class="kafix-vrow"><span class="kafix-vlabel" id="kafix-l-c">Weitere Muskeln (nicht behandelt)</span><div class="kafix-seg" role="radiogroup" aria-labelledby="kafix-l-c" data-grp="c">
<button type="button" role="radio" aria-checked="true" data-v="all">Beide Seiten</button>
<button type="button" role="radio" aria-checked="false" data-v="half">Eine Seite</button>
<button type="button" role="radio" aria-checked="false" data-v="off">Aus</button>
</div></div>
</div>
<button type="button" id="kafix-skull" class="kafix-skulltoggle" aria-pressed="false">Schädel einblenden</button> <div class="kafix-dev" hidden><button type="button" id="kafix-edit-mode" aria-controls="kafix-editor" aria-expanded="false">Muskeln paarig ausrichten</button> <button type="button" id="kafix-bone-edit" aria-controls="kafix-editor" aria-expanded="false">Schädel bearbeiten</button><div id="kafix-editor" hidden>
<p>Wähle die Muskelfläche in der Liste oder im Bild. Ziehe sie mit dem Finger oder verschiebe sie schrittweise mit + und −.</p>
<label>Muskelfläche <select id="kafix-part-choice"></select></label>
<div id="kafix-adjustments"></div>
<button type="button" id="kafix-undo" disabled>↶ Zurück</button> <button type="button" id="kafix-redo" disabled>↷ Wiederholen</button> <button type="button" id="kafix-restore">Diese Fläche zurücksetzen</button>
<button type="button" id="kafix-export">Korrekturen kopieren</button>
<textarea id="kafix-report" readonly hidden aria-label="Korrekturen zum Kopieren"></textarea><span id="kafix-edit-status" aria-live="polite"></span>
</div></div></div>
<div class="kafix-paper">
        <div class="kafix-fig-top"><span>Gesicht und Hals</span><span>Vorderansicht</span></div>
        <svg id="kafix-map" class="kafix-map" viewBox="-8 -3 416 506" role="group" aria-labelledby="kafix-atlas-title kafix-atlas-desc" xmlns="http://www.w3.org/2000/svg">
          <title id="kafix-atlas-title">Anatomischer Muskelatlas von Gesicht und Hals</title>
          <desc id="kafix-atlas-desc">Schematische Konturzeichnung mit Proportionen aus dem hochgeladenen Porträt mit schematisch dargestellter Gesichts- und Halsmuskulatur. Die Muskelflächen lassen sich antippen. Dieselbe Auswahl ist über die Behandlungsliste erreichbar. Goldene Pfeile zeigen die normale Muskelbewegung.</desc>
          <defs id="kafix-defs">
            
            <linearGradient id="kafix-portrait-x"><stop stop-color="#000"/><stop offset=".055" stop-color="#fff"/><stop offset=".945" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
            <linearGradient id="kafix-portrait-y" x2="0" y2="1"><stop stop-color="#000"/><stop offset=".014" stop-color="#fff"/><stop offset=".91" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
            <mask id="kafix-photo-edges" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="500"><rect width="400" height="500" fill="url(#kafix-portrait-x)"/></mask>
<mask id="kafix-photo-face" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="500"><image width="400" height="500" preserveAspectRatio="none" href="<?php echo esc_url( get_theme_file_uri( 'assets/atlas-maske.png' ) ); ?>"/></mask>
            <mask id="kafix-bustfade" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="500"><rect width="400" height="500" fill="url(#kafix-portrait-y)"/></mask>
            <marker id="kafix-tip" viewBox="0 0 8 8" refX="6.8" refY="4" markerWidth="3.7" markerHeight="3.7" orient="auto-start-reverse"><path d="M.8 .8 7.3 4 .8 7.2 2.7 4Z" fill="#ffe38b"/></marker>
          </defs>
          <g mask="url(#kafix-bustfade)">
            <g class="kafix-scheme" aria-hidden="true" pointer-events="none" fill="none"><defs><clipPath id="atlas-halbes-gesicht"><rect width="200" height="500"/></clipPath><g id="atlas-gesicht-links" clip-path="url(#atlas-halbes-gesicht)"><image class="kafix-throughlight" aria-hidden="true" pointer-events="none" mask="url(#kafix-photo-edges)" x="0" y="0" width="400" height="500" preserveAspectRatio="none" xmlns:xlink="http://www.w3.org/1999/xlink" href="<?php echo esc_url( get_theme_file_uri( 'assets/atlas-foto.jpg' ) ); ?>"/></g></defs><use href="#atlas-gesicht-links"/><use href="#atlas-gesicht-links" transform="translate(400 0) scale(-1 1)"/></g>
<g id="kafix-portrait"></g>
          </g>
          <g id="kafix-glabella-labels" visibility="hidden" aria-hidden="true" pointer-events="none">
            <g fill="none" stroke="#28665b" stroke-width=".95"><path d="M59 131H95L167 149"/><path d="M342 126H296L200 167"/></g>
            <g font-family="Arial,sans-serif" font-weight="600" font-size="12" fill="#155b50"><text x="48" y="133">A</text><text x="346" y="129">B</text></g>
          </g>
        </svg>
        <figcaption class="kafix-fig-caption">
          <span class="kafix-caption-title" id="kafix-caption-title">Alle Behandlungen im Überblick</span>
          <span class="kafix-caption-name" id="kafix-caption-name">Mimische Muskeln und Kaumuskulatur</span>
        </figcaption>
      </div>
      <div class="kafix-legend"><span><i class="kafix-swatch"></i><span id="kafix-legend-label">Behandelte Anteile</span></span><span><i class="kafix-review-dot"></i>Nur nach ärztlicher Prüfung</span><span><i class="kafix-context-dot"></i>Hier ausgesparte Muskeln</span><span class="kafix-skull-key"><i class="kafix-bone-dot"></i>Schädel</span><span><b aria-hidden="true">↗</b> Bewegungsrichtung</span><button type="button" class="kafix-reset cursor-interaction" hidden>Zur Übersicht</button></div>
    <div id="kafix-inspect" aria-live="polite" hidden><strong id="kafix-inspect-name"></strong><span id="kafix-inspect-note"></span></div></figure>
    <div class="kafix-panel" role="region" aria-label="Behandlungen und Muskelfunktionen">
      <h3 class="kafix-panel-title">Behandlungen</h3>
      <div class="kafix-list"></div>
      <div class="kafix-mobile-detail"></div>
    </div>
  </div>
  <footer class="kafix-footer">
    <div class="kafix-basics">Vereinfachte Darstellung zur Orientierung. Welche Muskeln bei Dir sinnvoll behandelt werden, besprechen wir im Erstgespräch. Neuromodulator: Wirkung nach 3–7 Tagen, voll nach etwa 2 Wochen, hält meist 3–6 Monate.</div>
    <details class="kafix-sources"><summary class="cursor-interaction">Fachliche Grundlagen</summary>
      <p>Die Grafik zeigt typische Muskelzüge in vereinfachter Vorderansicht. Welche Anwendung zugelassen ist, hängt vom jeweiligen Präparat und der Indikation ab.</p>
      <ul>
        <li><a href="https://www.kenhub.com/en/library/anatomy/the-facial-muscles" target="_blank" rel="noopener noreferrer">Anatomie der Gesichtsmuskulatur · Kenhub</a></li>
        <li><a href="https://www.fachinfo.de/fi/detail/011879/azzalure-r" target="_blank" rel="noopener noreferrer">Fachinformation Azzalure</a> · Glabellafalten, seitliche Augenfalten und Wirkmechanismus</li>
        <li><a href="https://www.fachinfo.de/fi/detail/009611/vistabel-r-4-allergan-einheiten-0-1-ml-pulver-zur-herstellung-einer-injektionsloesung" target="_blank" rel="noopener noreferrer">Fachinformation Vistabel</a> · Stirn, Glabella und Augenregion</li>
        <li><a href="https://www.ncbi.nlm.nih.gov/books/NBK574523/" target="_blank" rel="noopener noreferrer">StatPearls · Botulinum Toxin Treatment of the Upper Face</a> · Muskelzüge und Brauenposition</li>
        <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC13709392/" target="_blank" rel="noopener noreferrer">Toxins · Anatomische Übersicht</a> · Nase, Mund, Kinn, Kiefer und Hals</li>
        <li><a href="https://pubmed.ncbi.nlm.nih.gov/35577306/" target="_blank" rel="noopener noreferrer">Systematische Übersicht zum Zahnfleischlächeln</a></li>
        <li><a href="https://pubmed.ncbi.nlm.nih.gov/40377719/" target="_blank" rel="noopener noreferrer">Systematische Übersicht zum Lip Flip</a></li>
        <li><a href="https://pubmed.ncbi.nlm.nih.gov/35710887/" target="_blank" rel="noopener noreferrer">Evidenzübersicht zur Masseterbehandlung</a></li>
        <li><a href="https://pubmed.ncbi.nlm.nih.gov/37171263/" target="_blank" rel="noopener noreferrer">Vektoranalyse zur Funktion des Platysmas</a></li>
      </ul>
    </details>
  </footer>
  <span class="kafix-sr" id="kafix-live" aria-live="polite"></span>
</div>
  </div>
</section>
<?php
}
