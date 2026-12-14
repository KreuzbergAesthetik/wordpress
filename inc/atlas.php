<?php
/** Muskelatlas: Markup des Abschnitts (wird auf der Seite Behandlungen unter der Preisliste ausgegeben). */
if ( ! defined( 'ABSPATH' ) ) { exit; }
function ka_atlas_dict() {
	static $d = null;
	if ( null === $d ) {
		$d    = array();
		$lang = function_exists( 'ka_lang' ) ? ka_lang() : 'de';
		$file = get_theme_file_path( 'inc/lang/atlas-' . $lang . '.json' );
		if ( 'de' !== $lang && file_exists( $file ) ) {
			$j = json_decode( file_get_contents( $file ), true );
			if ( is_array( $j ) ) { $d = $j; }
		}
	}
	return $d;
}
/** Übersetzt Text und aria-label im Markup anhand des Wörterbuchs (nur ganze Texte, nie Teilwörter). */
function ka_atlas_translate( $html ) {
	$d = ka_atlas_dict();
	if ( ! $d ) { return $html; }
	$html = preg_replace_callback( '/>([^<>]+)</u', function ( $m ) use ( $d ) {
		$t = trim( $m[1] );
		return ( '' !== $t && isset( $d[ $t ] ) ) ? '>' . str_replace( $t, esc_html( $d[ $t ] ), $m[1] ) . '<' : $m[0];
	}, $html );
	return preg_replace_callback( '/aria-label="([^"]+)"/u', function ( $m ) use ( $d ) {
		return isset( $d[ $m[1] ] ) ? 'aria-label="' . esc_attr( $d[ $m[1] ] ) . '"' : $m[0];
	}, $html );
}
function ka_atlas() {
	ob_start();
	?>
<div class="wrap divwrap" aria-hidden="true"><div class="div"><span class="hgi"></span></div></div>
<section id="muskelatlas" class="atlas-sec" aria-labelledby="atlas-h2">
  <div class="wrap">
    <div class="atlas-card">
    <div class="atlas-pillwrap"><details class="atlas-toggle"><summary class="eyebrow"><span class="atlas-pill-t">Muskelatlas</span><i class="atlas-pm" aria-hidden="true"></i></summary></details></div>
    <div class="atlas-head">
      <p class="atlas-kick"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.6 10.8c.6.5 1 1.2 1 2V16h5.2v-.2c0-.8.4-1.5 1-2A6 6 0 0 0 12 3Z"/><path d="M12 .8v.9M4.4 4.4l.6.6M19.6 4.4l-.6.6M1.5 11h.9M21.6 11h.9"/></svg><span>Für besonders Interessierte</span></p>
      <h2 id="atlas-h2">Eine kleine Anatomie-Exkursion</h2>
      <p class="atlas-sub">Wähle einen Muskel oder eine Gesichtsregion durch Tippen auf das Bild oder im Menü.</p>
    </div>
    <div class="atlas-body" hidden>
<div id="kafix-mimik" lang="<?php echo esc_attr( ka_lang() ); ?>" data-mode="light">
<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>
</defs></svg>

  <div class="kafix-layout">
    <div class="kafix-mobile-picker">
      <label for="kafix-select">Muskel wählen</label>
      <select id="kafix-select"><option value="">Alle Muskeln im Überblick</option></select>
    </div>
    <figure class="kafix-figure">
      <div class="kafix-tools"><div class="kafix-dev" hidden><label>Zeichenstil <select id="kafix-art-style"><option value="kontur">Feine Kontur</option><option value="flaeche">Farbflächen</option><option value="blau">Blaupause</option></select></label></div>
 <div class="kafix-dev" hidden><button type="button" id="kafix-edit-mode" aria-controls="kafix-editor" aria-expanded="false">Muskeln paarig ausrichten</button> <button type="button" id="kafix-bone-edit" aria-controls="kafix-editor" aria-expanded="false">Schädel bearbeiten</button><div id="kafix-editor" hidden>
<p>Wähle die Muskelfläche in der Liste oder im Bild. Ziehe sie mit dem Finger oder verschiebe sie schrittweise mit + und −.</p>
<label>Muskelfläche <select id="kafix-part-choice"></select></label>
<div id="kafix-adjustments"></div>
<button type="button" id="kafix-undo" disabled>↶ Zurück</button> <button type="button" id="kafix-redo" disabled>↷ Wiederholen</button> <button type="button" id="kafix-restore">Diese Fläche zurücksetzen</button>
<button type="button" id="kafix-export">Korrekturen kopieren</button>
<textarea id="kafix-report" readonly hidden aria-label="Korrekturen zum Kopieren"></textarea><span id="kafix-edit-status" aria-live="polite"></span>
</div></div></div>
<div class="kafix-paper">
        
        <svg id="kafix-map" class="kafix-map" viewBox="-8 -3 416 506" role="group" aria-labelledby="kafix-atlas-title kafix-atlas-desc" xmlns="http://www.w3.org/2000/svg">
          <title id="kafix-atlas-title">Anatomischer Muskelatlas von Gesicht und Hals</title>
          <desc id="kafix-atlas-desc">Schematische Konturzeichnung mit Proportionen aus dem hochgeladenen Porträt mit schematisch dargestellter Gesichts- und Halsmuskulatur. Die Muskelflächen lassen sich antippen. Dieselbe Auswahl ist über die Liste erreichbar. Goldene Pfeile zeigen die normale Muskelbewegung.</desc>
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
        <div class="kafix-bar" role="group" aria-label="Anzeige der Muskeln">
<div class="kafix-vrow"><i class="kafix-swatch" aria-hidden="true"></i><span class="kafix-vlabel" id="kafix-l-t">Zugelassene Anwendungsgebiete</span><div class="kafix-seg" role="radiogroup" aria-labelledby="kafix-l-t" data-grp="t">
<button type="button" role="radio" aria-checked="true" data-v="all" aria-label="Beide Seiten"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="currentColor" stroke="currentColor" stroke-width="1.6"/></svg></button>
<button type="button" role="radio" aria-checked="false" data-v="half" aria-label="Eine Seite"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 2.5a7.5 7.5 0 0 0 0 15z" fill="currentColor"/></svg></button>
<button type="button" role="radio" aria-checked="false" data-v="off" aria-label="Aus"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
</div></div>
<div class="kafix-vrow kafix-vrow-r"><i class="kafix-review-dot" aria-hidden="true"></i><span class="kafix-vlabel" id="kafix-l-r">Muskeln mit Einzelfallprüfung</span><div class="kafix-seg" role="radiogroup" aria-labelledby="kafix-l-r" data-grp="r">
<button type="button" role="radio" aria-checked="true" data-v="all" aria-label="Beide Seiten"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="currentColor" stroke="currentColor" stroke-width="1.6"/></svg></button>
<button type="button" role="radio" aria-checked="false" data-v="half" aria-label="Eine Seite"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 2.5a7.5 7.5 0 0 0 0 15z" fill="currentColor"/></svg></button>
<button type="button" role="radio" aria-checked="false" data-v="off" aria-label="Aus"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
</div></div>
<div class="kafix-vrow"><i class="kafix-context-dot" aria-hidden="true"></i><span class="kafix-vlabel" id="kafix-l-c">Muskeln zur Orientierung</span><div class="kafix-seg" role="radiogroup" aria-labelledby="kafix-l-c" data-grp="c">
<button type="button" role="radio" aria-checked="true" data-v="all" aria-label="Beide Seiten"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="currentColor" stroke="currentColor" stroke-width="1.6"/></svg></button>
<button type="button" role="radio" aria-checked="false" data-v="half" aria-label="Eine Seite"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M10 2.5a7.5 7.5 0 0 0 0 15z" fill="currentColor"/></svg></button>
<button type="button" role="radio" aria-checked="false" data-v="off" aria-label="Aus"><svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><circle cx="10" cy="10" r="7.5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
</div></div></div><button type="button" id="kafix-skull" class="kafix-skulltoggle" aria-pressed="false" aria-label="Knochen einblenden" title="Knochen einblenden"><svg viewBox="0 0 24 24" width="25" height="25" fill="currentColor" aria-hidden="true"><g transform="rotate(-45 12 12)"><rect x="6" y="10" width="12" height="4" rx="1"/><circle cx="5.2" cy="9.2" r="2.6"/><circle cx="5.2" cy="14.8" r="2.6"/><circle cx="18.8" cy="9.2" r="2.6"/><circle cx="18.8" cy="14.8" r="2.6"/></g></svg></button><figcaption class="kafix-fig-caption">
          <span class="kafix-caption-title" id="kafix-caption-title">Alle Muskeln im Überblick</span>
          <span class="kafix-caption-name" id="kafix-caption-name">Mimische Muskeln und Kaumuskulatur</span>
        </figcaption>
      </div>
      <div class="kafix-legend"><span><i class="kafix-swatch"></i><span id="kafix-legend-label">Zugelassene Anwendungsgebiete</span></span><span><i class="kafix-review-dot"></i>Muskeln mit Einzelfallprüfung</span><span><i class="kafix-context-dot"></i>Muskeln zur Orientierung</span><span class="kafix-skull-key"><i class="kafix-bone-dot"></i>Knochen</span><span><b aria-hidden="true">↗</b> Bewegungsrichtung</span><button type="button" class="kafix-reset cursor-interaction" hidden>Zur Übersicht</button></div>
    <div id="kafix-inspect" aria-live="polite" hidden><strong id="kafix-inspect-name"></strong><span id="kafix-inspect-note"></span></div></figure>
    <div class="kafix-panel" role="region" aria-label="Muskeln des Gesichts und Halses und ihre Funktion">
      <h3 class="kafix-panel-title">Muskeln des Gesichts und Halses und ihre Funktion</h3>
      <div class="kafix-list"></div><p class="kafix-foot" hidden>Ein Neuromodulator ist in Deutschland für Zornesfalte, Stirnfalten und Krähenfüße zugelassen. Für die übrigen Muskeln zeigt der Atlas nur Lage und Funktion.</p>
      <div class="kafix-mobile-detail"></div>
    </div>
  </div>
  <div class="kafix-footer">
    <button type="button" class="kafix-ibtn kafix-footbtn" aria-expanded="false" aria-controls="kafix-footer-txt" aria-label="Hinweise"><i aria-hidden="true">i</i></button>
    <div id="kafix-footer-txt" hidden>
    <div class="kafix-basics">Vereinfachte Darstellung zur Orientierung. Angaben zum Neuromodulator (Botulinumtoxin Typ A) nur für die zugelassenen Anwendungsgebiete: Wirkung nach 3–7 Tagen, voll nach etwa 2 Wochen, hält meist 3–6 Monate.</div>
    <div class="kafix-basics kafix-notice" style="margin-top:8px">Dieser Atlas dient der allgemeinen Information über Anatomie und Funktion der Gesichtsmuskeln und zeigt sie vereinfacht. Er ist keine Werbung für eine Behandlung und ersetzt keine ärztliche Beratung.</div>
    </div>
  </div>
  <span class="kafix-sr" id="kafix-live" aria-live="polite"></span>
</div>
    </div>
    </div>
  </div>
</section>
<?php
	echo ka_atlas_translate( ob_get_clean() );
}
