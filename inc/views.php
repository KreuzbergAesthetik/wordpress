<?php
/**
 * Ansichten: Startseite und Unterseiten.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

function ka_url( $slug ) { return home_url( '/' . ( function_exists( 'ka_lang_prefix' ) ? ka_lang_prefix() : '' ) . $slug . '/' ); }

/** Adresse einer bestehenden Seite (zum Beispiel Datenschutz), auch wenn die Seitenadresse leicht abweicht. */
function ka_legal_url( $slugs ) {
	foreach ( (array) $slugs as $slug ) {
		$page = get_page_by_path( $slug );
		if ( $page ) { return get_permalink( $page ); }
	}
	return ka_url( reset( $slugs ) );
}

/** Unterpunkte der Seiten – für die Aufklapplisten der Kopfleiste und das Seitenmenü. */
function ka_subpages() {
	/* Name, Adresse (beides auch im Seitenmenü), Symbol und Erklärzeile der Kopfleiste */
	return array(
	  'services' => array(
	    array( ka_t( 'Liste' ), ka_url( 'leistungen' ) . '#preisliste', 'list', ka_t( 'Alle Behandlungen mit Preisen' ) ),
	    array( ka_t( 'Chat' ), ka_url( 'leistungen' ) . '#chat-hilfe', 'bubble', ka_t( 'Finde, was zu Dir passt' ) ),
	  ),
	  'about' => array(
	    array( ka_t( 'Lebenslauf' ), ka_url( 'ueber-mich' ), 'cap', ka_t( 'Mein Weg nach Kreuzberg' ) ),
	    array( ka_t( 'Philosophie & Werte' ), ka_url( 'ueber-mich' ) . '#philosophie', 'heart', ka_t( 'Wofür ich stehe' ) ),
	  ),
	  'process' => array(
	    array( ka_t( 'Ablauf' ), ka_url( 'ablauf' ) . '#ablauf', 'hourglass', ka_t( 'Schritt für Schritt zur Behandlung' ) ),
	    array( ka_t( 'Checkliste' ), ka_url( 'ablauf' ) . '#checkliste', 'clipboard', ka_t( 'Gut vorbereitet zum Termin' ) ),
	    array( ka_t( 'FAQ' ), ka_url( 'ablauf' ) . '#fragen', 'question', ka_t( 'Häufige Fragen' ) ),
	  ),
	);
}

/** Seitenanfang: Hinweis, Grafiken, Kopfleiste. */
function ka_chrome() {
	?>
<?php if ( KA_DRAFT ) : ?><div class="draft">Entwurf. Alle Texte sind Vorschläge. Markierte [Stellen] musst Du mit Deinen Angaben ergänzen.</div><?php endif; ?>

<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">
  <defs>
    <symbol id="hgs" viewBox="0 0 24 40"><path d="M3 2h18v3c0 6-6 9-6 15s6 9 6 15v3H3v-3c0-6 6-9 6-15S3 11 3 5z" stroke="currentColor" stroke-width="2" stroke-linejoin="round" fill="none"/></symbol>
  </defs>
</svg>
<div class="loader" aria-hidden="true"><span class="hgi"></span></div>
<div class="page">
<div class="tint" id="tint" aria-hidden="true"><i class="a"></i><i class="b"></i></div>

<div class="mast" id="mast">
  <nav class="mastnav" id="mastnav" aria-label="<?php echo esc_attr( ka_t( 'Hauptnavigation' ) ); ?>">
    <a class="pl" href="<?php echo esc_url( ka_home() ); ?>" aria-label="<?php echo esc_attr( ka_t( 'Zur Startseite' ) ); ?>"><span class="slot-hg"></span></a>
    <div class="mn-links">
      <?php
      $ka_cur = isset( $GLOBALS['ka_view'] ) ? $GLOBALS['ka_view'] : '';
      foreach ( array(
        array( 'services', ka_url( 'leistungen' ), ka( 'lei_eyebrow' ) ),
        array( 'about', ka_url( 'ueber-mich' ), ka( 'about_eyebrow' ) ),
        array( 'process', ka_url( 'ablauf' ), ka( 'abl_eyebrow' ) ),
        array( 'info', ka_url( 'info' ), esc_html( ka_t( 'Info' ) ) ),
        array( 'contact', ka_url( 'kontakt' ), ka( 'kon_eyebrow' ) ),
      ) as $it ) :
        $ka_dd = ka_subpages();
        $ka_has_dd = isset( $ka_dd[ $it[0] ] );
        if ( $ka_has_dd ) : ?><span class="mn-grp"><?php endif;
        ?><a href="<?php echo esc_url( $it[1] ); ?>"<?php echo ( $ka_cur === $it[0] ) ? ' aria-current="page"' : ''; ?>><?php echo $it[2]; ?></a><?php
        if ( $ka_has_dd ) : ?><span class="mn-dd"><span class="mn-dd-box"><?php foreach ( $ka_dd[ $it[0] ] as $sb ) : ?><a href="<?php echo esc_url( $sb[1] ); ?>"><span class="mn-dd-ico"><?php echo ka_icon( $sb[2] ); ?></span><span class="mn-dd-txt"><b><?php echo esc_html( $sb[0] ); ?></b><small><?php echo esc_html( $sb[3] ); ?></small></span></a><?php endforeach; ?></span></span></span><?php endif;
      endforeach; ?>
    </div>
    <a class="mn-cta" href="<?php echo esc_url( ka_sms_href() ); ?>" target="_blank" rel="noopener"><?php echo ka_icon( 'calendar' ); ?><span><?php echo esc_html( ka_t( 'Termin anfragen' ) ); ?></span></a>
    <button class="hb" id="hbbtn" type="button" aria-label="<?php echo esc_attr( ka_t( 'Menü öffnen' ) ); ?>" aria-expanded="false" aria-controls="navmenu"><span></span><svg class="hb-sl" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M3 7h10M17 7h4M3 17h4M11 17h10" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/><circle cx="15" cy="7" r="2.2" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="9" cy="17" r="2.2" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
    <button class="logo-btn" id="logobtn" type="button" aria-label="<?php echo esc_attr( ka_t( 'Menü öffnen' ) ); ?>" aria-expanded="false" aria-controls="navmenu"></button>
  </nav>
  <a class="wm" id="wm" href="<?php echo esc_url( ka_home() ); ?>"><span class="wm-in"><?php echo ka( 'brand' ); ?></span></a>
  <div class="wmk" id="wmk" aria-hidden="true"><span class="lg-s"></span><span class="lg-f" id="lgf"></span><span class="ls" id="lgs"></span><span class="wst" id="lgt"></span></div>
</div>
<?php
}

/** Seitenende: Fußzeile, Menü, Nachricht-Knopf. */
function ka_footer() {
	$sms  = esc_attr( ka_sms_href() );
	$mail = esc_attr( ka_mail_href() );
	?>
<footer>
  <div class="wrap ft3">
    <a class="ft-l" href="<?php echo esc_url( ka_legal_url( array( 'impressum' ) ) ); ?>"><?php echo esc_html( ka_t( 'Impressum' ) ); ?></a>
    <a class="ft-home" href="<?php echo esc_url( ka_home() ); ?>" aria-label="<?php echo esc_attr( ka_t( 'Zur Startseite' ) ); ?>"><span class="logo-img footer-logo" aria-hidden="true"></span></a>
    <a class="ft-r" href="<?php echo esc_url( ka_legal_url( array( 'datenschutz', 'datenschutzerklaerung', 'datenschutzerklarung' ) ) ); ?>"><?php echo esc_html( ka_t( 'Datenschutz' ) ); ?></a>
  </div>
</footer>
</div>

<div class="scrim" id="scrim"></div>
<aside class="side" id="navmenu" role="dialog" aria-modal="true" aria-label="<?php echo esc_attr( ka_t( 'Menü' ) ); ?>" aria-hidden="true">
  <div class="side-top"><div class="wmk wmk-side" id="sidehg" aria-hidden="true"><span class="lg-s"></span><span class="lg-f"></span><span class="ls"></span><span class="wst"></span></div><a class="side-home" href="<?php echo esc_url( ka_home() ); ?>" aria-label="<?php echo esc_attr( ka_t( 'Zur Startseite' ) ); ?>"></a><button class="side-close" id="sideclose" type="button" aria-label="<?php echo esc_attr( ka_t( 'Menü schließen' ) ); ?>">&times;</button></div>
  <button class="side-pages-t" id="sidepages" type="button" aria-expanded="false" aria-controls="sidelinks"><span><?php echo esc_html( ka_t( 'Seiten' ) ); ?></span><i aria-hidden="true"></i></button>
  <nav class="side-links" id="sidelinks" aria-label="<?php echo esc_attr( ka_t( 'Menü' ) ); ?>">
    <?php
    $ka_cur = isset( $GLOBALS['ka_view'] ) ? $GLOBALS['ka_view'] : '';
    $ka_items = array(
      array( 'home', ka_home(), ka_t( 'Start' ) ),
      array( 'services', ka_url( 'leistungen' ), 'de' === ka_lang() ? ka( 'lei_eyebrow' ) : esc_html( ka_t( 'Behandlungen und Preise' ) ) ),
      array( 'about', ka_url( 'ueber-mich' ), ka( 'about_eyebrow' ) ),
      array( 'process', ka_url( 'ablauf' ), ka( 'abl_eyebrow' ) ),
      array( 'info', ka_url( 'info' ), esc_html( ka_t( 'Info' ) ) ),
      array( 'contact', ka_url( 'kontakt' ), ka( 'kon_eyebrow' ) ),
    );
    $ka_sub = ka_subpages();
    foreach ( $ka_items as $it ) :
      $ka_has_sub = isset( $ka_sub[ $it[0] ] );
      if ( $ka_has_sub ) : $ka_open = ( $ka_cur === $it[0] ); ?><div class="side-grp<?php echo $ka_open ? ' open' : ''; ?>"><?php endif; ?>
      <a href="<?php echo esc_url( $it[1] ); ?>"<?php echo ( $ka_cur === $it[0] ) ? ' aria-current="page"' : ''; ?>><?php echo $it[2]; ?></a>
    <?php if ( $ka_has_sub ) : ?><button type="button" class="side-tg" aria-expanded="<?php echo $ka_open ? 'true' : 'false'; ?>" aria-label="<?php echo esc_attr( ka_t( 'Unterpunkte ein- oder ausklappen' ) . ': ' . wp_strip_all_tags( $it[2] ) ); ?>"><i aria-hidden="true"></i></button>
    <div class="side-subs"><?php foreach ( $ka_sub[ $it[0] ] as $sb ) : ?><a class="side-sub" href="<?php echo esc_url( $sb[1] ); ?>"><?php echo esc_html( $sb[0] ); ?></a><?php endforeach; ?></div></div>
    <?php endif; ?>
    <?php endforeach; ?>
  </nav>
  <div class="div side-div" aria-hidden="true"><span class="hgi"></span></div>
  <div class="appearance-control">
    <span class="ac-label" id="ac-label"><?php echo esc_html( ka_t( 'Darstellung' ) ); ?></span>
    <select id="ka-appearance" name="ka-appearance" aria-labelledby="ac-label" tabindex="-1">
      <option value="auto"><?php echo esc_html( ka_t( 'Wie auf Deinem Gerät' ) ); ?></option>
      <option value="light"><?php echo esc_html( ka_t( 'Hell' ) ); ?></option>
      <option value="dark"><?php echo esc_html( ka_t( 'Dunkel' ) ); ?></option>
    </select>
    <div class="seg" role="radiogroup" aria-labelledby="ac-label">
      <button type="button" role="radio" aria-checked="false" data-v="light" aria-label="<?php echo esc_attr( ka_t( 'Hell' ) ); ?>"><?php echo ka_icon( 'sun' ); ?><span><?php echo esc_html( ka_t( 'Hell' ) ); ?></span></button>
      <button type="button" role="radio" aria-checked="false" data-v="dark" aria-label="<?php echo esc_attr( ka_t( 'Dunkel' ) ); ?>"><?php echo ka_icon( 'moon' ); ?><span><?php echo esc_html( ka_t( 'Dunkel' ) ); ?></span></button>
      <button type="button" role="radio" aria-checked="false" data-v="auto" aria-label="<?php echo esc_attr( ka_t( 'Gerät' ) ); ?>"><?php echo ka_icon( 'device' ); ?><span><?php echo esc_html( ka_t( 'Gerät' ) ); ?></span></button>
    </div>
  </div>
  <div class="lang-control">
    <span class="ac-label" id="lang-label"><?php echo esc_html( ka_t( 'Sprache' ) ); ?></span>
    <div class="seg seg-lang" role="group" aria-labelledby="lang-label">
      <?php foreach ( ka_langs() as $lc => $ln ) : ?><a class="<?php echo ka_lang() === $lc ? 'on' : ''; ?>" href="<?php echo esc_url( ka_url_in( $lc, ka_current_slug() ) ); ?>" hreflang="<?php echo esc_attr( $lc ); ?>" lang="<?php echo esc_attr( $lc ); ?>" title="<?php echo esc_attr( $ln ); ?>"<?php echo ka_lang() === $lc ? ' aria-current="true"' : ''; ?>><?php echo esc_html( strtoupper( $lc ) ); ?></a><?php endforeach; ?>
    </div>
  </div>
  <div class="wmk side-wm" aria-hidden="true"><span class="lg-s"></span><span class="lg-f"></span></div>
  <label class="calm-control"><span class="calm-t"><?php echo esc_html( ka_t( 'Animationen' ) ); ?></span><span class="calm-state" aria-hidden="true" data-on="<?php echo esc_attr( ka_t( 'An' ) ); ?>" data-off="<?php echo esc_attr( ka_t( 'Aus' ) ); ?>"></span><span class="calm-sw"><input type="checkbox" id="ka-calm" aria-label="<?php echo esc_attr( ka_t( 'Animationen reduzieren' ) ); ?>"><i class="sw" aria-hidden="true"></i></span></label>
  <div class="side-contact">
    <a class="btn btn-wa-ico side-form" href="<?php echo $sms; ?>" aria-label="<?php echo esc_attr( ka_raw( 'msg_label' ) ); ?>"><?php echo ka_icon( 'whatsapp' ); ?></a>
    <a class="btn btn-wa-ico side-form" href="<?php echo $mail; ?>" aria-label="<?php echo esc_attr( ka_t( 'E-Mail schreiben an' ) ); ?> <?php echo esc_attr( wp_strip_all_tags( ka( 'email' ) ) ); ?>"><?php echo ka_icon( 'mail' ); ?></a>
    <a class="btn btn-wa-ico side-form" href="<?php echo esc_url( ka_url( 'kontakt' ) ); ?>" aria-label="<?php echo esc_attr( ka_t( 'Zum Kontaktformular' ) ); ?>"><?php echo ka_icon( 'document' ); ?></a>
  </div>
</aside>
<?php
}

/** Eine komplette Seite ausgeben. */
function ka_render( $view ) {
	$GLOBALS['ka_view'] = $view;
	get_header();
	ka_chrome();
	$slug = array( 'home' => 'home', 'about' => 'ueber-mich', 'services' => 'leistungen', 'process' => 'ablauf', 'contact' => 'kontakt', 'info' => 'info', 'legal' => 'impressum' );
	echo '<div class="kview" data-view="' . esc_attr( isset( $slug[ $view ] ) ? $slug[ $view ] : $view ) . '">';
	echo '<main class="view view-' . esc_attr( $view ) . '">';
	call_user_func( 'ka_view_' . $view );
	if ( ! in_array( $view, array( 'home', 'contact' ), true ) ) { ka_contact_band( 'legal' !== $view ); }
	if ( 'contact' === $view ) { ka_next_link(); }
	echo '</main></div>';
	ka_footer();
	get_footer();
}


/** Link zur nächsten Seite („Hier geht’s weiter zu: …“), steht über dem Kontakt-Band bzw. über der Fußzeile. */
function ka_next_link() {
	return; /* „Hier geht’s weiter zu …“ entfällt auf allen Seiten */
	$view = isset( $GLOBALS['ka_view'] ) ? $GLOBALS['ka_view'] : 'home';
	$next = array(
		'home'     => array( ka_url( 'leistungen' ), ka_raw( 'lei_eyebrow' ) ),
		'services' => array( ka_url( 'ueber-mich' ), ka_raw( 'about_eyebrow' ) ),
		'about'    => array( ka_url( 'ablauf' ), ka_raw( 'abl_eyebrow' ) ),
		'contact'  => array( ka_home(), ka_t( 'Startseite' ) ),
		'legal'    => array( ka_home(), ka_t( 'Startseite' ) ),
	);
	if ( isset( $next[ $view ] ) ) : $pre = ( 'contact' === $view || 'legal' === $view ) ? esc_html( ka_t( 'Hier geht’s zurück zur' ) ) : esc_html( ka_t( 'Hier geht’s weiter zu:' ) ); ?>
<p class="next-link"><a href="<?php echo esc_url( $next[ $view ][0] ); ?>"><span class="nl-pre"><?php echo $pre; ?></span> <span class="nl-t"><?php echo esc_html( $next[ $view ][1] ); ?></span> <span class="nl-arrow" aria-hidden="true">&rarr;</span></a></p>
<?php endif;
}

/** Kontakt-Band (Startseite und alle Unterseiten außer Kontakt). */
function ka_contact_band( $with_next = true ) {
	$sms  = esc_attr( ka_sms_href() );
	$mail = esc_attr( ka_mail_href() );
	if ( $with_next ) { ka_next_link(); }
	?>
<section class="sum sum-kon" aria-labelledby="sum-kon-h">
  <span class="kon-hg" aria-hidden="true"><span class="hgi hg-top"></span><span class="hgi hg-bot"></span></span>
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow"><a class="eyebrow-link" href="<?php echo esc_url( ka_url( 'kontakt' ) ); ?>"><?php echo ka( 'kon_eyebrow' ); ?></a></p>
      <?php if ( 'about' === $view && '' !== ka_raw( 'about_invite' ) ) : ?>
      <h2 id="sum-kon-h" class="kon-invite"><?php echo ka( 'about_invite' ); ?></h2>
      <?php else : ?>
      <h2 id="sum-kon-h"><?php echo ka( 'kon_h2' ); ?></h2>
      <?php endif; ?>
    </div>
    <p class="sum-more sum-contact">
      <a class="btn deep" href="<?php echo $mail; ?>"><?php echo ka_icon( 'mail' ); ?><?php echo esc_html( ka_t( 'E-Mail' ) ); ?></a>
      <a class="btn deep btn-wa-ico" href="<?php echo $sms; ?>" aria-label="WhatsApp"><?php echo ka_icon( 'whatsapp' ); ?></a>
      <a class="btn deep" href="<?php echo esc_url( ka_url( 'kontakt' ) ); ?>"><?php echo ka_icon( 'document' ); ?><?php echo esc_html( ka_t( 'Formular' ) ); ?></a>
    </p>
    <?php if ( '' !== ka_raw( 'kon_addr' ) ) : ?>
    <p class="kon-addr">
      <?php if ( '' !== ka_raw( 'kon_addr' ) ) : ?><span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg><?php echo ka( 'kon_addr' ); ?></span><?php endif; ?>
    </p>
    <?php endif; ?>
  </div>
</section>
<?php
}

/** Teaser-Kacheln der Startseite. */
/** Startseite: Büste mit Zonen, Linien führen zu Behandlung, Preis und Muskelatlas. */
function ka_zone_plate() {
	$pos = array( array( 'l', .52, .35 ), array( 'l', .31, .47 ), array( 'r', .64, .56 ), array( 'l', .52, .66 ), array( 'r', .50, .86 ) );
	$z   = array();
	foreach ( ka_lines( 'zones' ) as $i => $l ) {
		if ( ! isset( $pos[ $i ] ) ) { break; }
		$c = array_map( 'trim', explode( '|', $l ) );
		$z[] = array( 'p' => $pos[ $i ], 'zone' => $c[0], 'treat' => isset( $c[1] ) ? $c[1] : '', 'price' => isset( $c[2] ) ? $c[2] : '', 'grp' => isset( $c[3] ) ? $c[3] : '', 'atlas' => isset( $c[4] ) ? $c[4] : '' );
	}
	if ( ! $z ) { return; }
	?>
    <div class="zt" id="zonen">
      <div class="zt-ex">
        <span class="zt-fig"><img class="zt-img" src="<?php echo esc_url( get_theme_file_uri( 'assets/zone-bust.webp' ) ); ?>" width="425" height="800" alt="<?php echo esc_attr( ka_t( 'Tippe auf eine Zone' ) ); ?>" loading="lazy"></span>
        <a class="zt-more" href="<?php echo esc_url( ka_url( 'leistungen' ) ); ?>"><?php echo esc_html( ka_t( '… und vieles mehr' ) ); ?></a>
        <?php foreach ( $z as $i => $t ) : ?>
        <div class="zt-item zt-<?php echo esc_attr( $t['p'][0] ); ?>" style="--x:<?php echo esc_attr( $t['p'][1] * 100 ); ?>%;--y:<?php echo esc_attr( $t['p'][2] * 100 ); ?>%">
          <button type="button" class="zt-dot" aria-expanded="false" aria-label="<?php echo esc_attr( $t['zone'] ); ?>"></button>
          <div class="zt-pop">
            <a class="zt-main" href="<?php echo esc_url( ka_url( 'leistungen' ) . ( $t['grp'] ? '#grp-' . $t['grp'] : '' ) ); ?>"><small class="zt-kat"><?php echo esc_html( $t['treat'] ); ?></small><b><?php echo esc_html( $t['zone'] ); ?></b><span><?php echo esc_html( $t['price'] ); ?></span></a>
          </div>
        </div>
        <?php endforeach; ?>
      </div>
    </div>
	<?php
}

function ka_view_home() {
	$sms  = esc_attr( ka_sms_href() );
	$mail = esc_attr( ka_mail_href() );
	$portrait = ka_raw( 'portrait_url' );
	if ( '' === $portrait ) { $portrait = get_theme_file_uri( 'assets/portrait.webp' ); }
	$about_teaser = '';
	if ( preg_match_all( '#<p\b[^>]*>(.*?)</p>#is', ka_html( 'about_main' ), $about_paragraphs ) ) {
		$plain = trim( preg_replace( '/\s+/u', ' ', wp_strip_all_tags( implode( ' ', array_slice( $about_paragraphs[1], 0, 2 ) ) ) ) );
		if ( mb_strlen( $plain ) > 240 ) {
			$cut  = mb_substr( $plain, 0, 240 );
			$pos  = max( (int) mb_strrpos( $cut, '. ' ), (int) mb_strrpos( $cut, '! ' ) );
			$plain = $pos > 90 ? mb_substr( $cut, 0, $pos + 1 ) : rtrim( $cut, " ,;" ) . ' …';
		}
		$about_teaser = '<p>' . esc_html( $plain ) . '</p>';
	}
	?>
<div class="hero-only">
  <div class="pin" id="pin"><div class="pinned">
  <header class="hero6" id="start">
    <div class="h6-card">
      <figure class="h6-bust" aria-hidden="true">
        <img class="h6-img h6-img-l" src="<?php echo esc_url( get_theme_file_uri( 'assets/hero-bust.webp' ) ); ?>" width="1120" height="1452" alt="" fetchpriority="high">
        <img class="h6-img h6-img-d" src="<?php echo esc_url( get_theme_file_uri( 'assets/hero-bust-dark.webp' ) ); ?>" width="1120" height="1452" alt="" loading="lazy">
        <img class="h6-img h6-img-p" src="<?php echo esc_url( get_theme_file_uri( 'assets/hero-bust-card.webp' ) ); ?>" width="1012" height="1412" alt="" loading="lazy">
      </figure>
      <div class="h6-copy">
        <p class="h6-tag"><?php echo ka_inline( 'hero_tag' ); ?></p>
        <p class="hero-greeting h6-lead"><?php echo ka( 'lead_in' ); ?></p>
        <h1 class="hero-brand h6-brand" id="wmslot"><?php echo ka( 'hero_brand' ); ?></h1>
        <p class="h6-loc"><?php echo ka( 'hero_loc' ); ?></p>
        <p class="h6-actions">
          <a class="btn hero-act h6-btn h6-btn-main" href="<?php echo esc_url( ka_url( 'leistungen' ) ); ?>"><?php echo ka_icon( 'sparkle', 'ico fillable h6-spk' ); ?><span><?php echo ka( 'lei_eyebrow' ); ?></span></a>
          <a class="btn hero-act h6-btn h6-btn-line" href="<?php echo esc_url( ka_url( 'kontakt' ) ); ?>"><?php echo ka_icon( 'mail', 'ico fillable' ); ?><span><?php echo ka( 'kon_eyebrow' ); ?></span></a>
        </p>
        <?php $was = preg_split( '/(?<=[.!?])\s+(?=[^.!?]+[.!?]$)/u', ka( 'hero_was' ), 2 ); /* der letzte Satz wird abgesetzt */ ?>
        <p class="h6-was"><?php echo $was[0]; ?><?php if ( isset( $was[1] ) ) : ?> <span class="h6-was-ende"><?php echo $was[1]; ?></span><?php endif; ?></p>
      </div>
    </div>
  </header>
  </div></div>
</div>

<div class="wrap hello-eb"><p class="eyebrow"><a class="eyebrow-link" href="<?php echo esc_url( ka_url( 'ueber-mich' ) ); ?>"><?php echo ka( 'about_eyebrow' ); ?></a></p></div>
<section class="sum-hello" aria-labelledby="hello-h">
  <div class="h7">
    <div class="h7-copy">
      <h2 class="h7-name" id="hello-h"><?php echo preg_replace( '/Manuel/', '<a class="name-link" href="' . esc_url( ka_url( 'ueber-mich' ) ) . '">Manuel</a>', ka( 'hero_name' ), 1 ); ?></h2>
      <p class="h7-sub"><?php echo ka( 'hero_sub' ); ?></p>
      <p class="h7-text"><?php echo ka( 'hero_text' ); ?></p>
      <div class="h7-phil">
        <h3 class="h7-phil-h"><a class="eyebrow phil-pill" href="<?php echo esc_url( ka_url( 'ueber-mich' ) . '#philosophie' ); ?>"><?php echo rtrim( ka( 'hero_phil_h' ), ':' ); ?></a></h3>
        <ul class="hero-vals h7-vals">
          <?php foreach ( ka_lines( 'hero_vals' ) as $i => $hv ) : ?>
          <li><a class="hv-link" href="<?php echo esc_url( ka_url( 'ueber-mich' ) . '#wert-' . (int) $i ); ?>"><?php echo ka_icon( ka_icon_for( $hv ) ); ?><span><?php echo esc_html( $hv ); ?></span></a></li>
          <?php endforeach; ?>
        </ul>
      </div>
    </div>
    <figure class="h7-portrait">
      <img class="h7-img" src="<?php echo esc_url( get_theme_file_uri( 'assets/portrait-hero-natuerlich.webp' ) ); ?>" width="2652" height="3750" alt="<?php echo esc_attr( ka_raw( 'portrait_alt' ) ); ?>" loading="lazy">
      <figcaption class="h7-cap"><?php echo esc_html( ka_t( 'Arzt seit 2018' ) ); ?></figcaption>
    </figure>
  </div>
</section>



<?php
	// Kurze Zusammenfassungen der Bereiche, in der Reihenfolge der Kacheln
	$groups = ka_groups();
	$steps  = ka_steps();
	$tl     = ka_timeline();
	$div    = '<div class="wrap divwrap" aria-hidden="true"><div class="div"><span class="hgi"></span></div></div>';
	?>
<?php echo $div; ?>
<section class="sum sum-lei" aria-labelledby="sum-lei-h">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow"><a class="eyebrow-link" href="<?php echo esc_url( ka_url( 'leistungen' ) ); ?>"><?php echo ka( 'lei_eyebrow' ); ?></a></p>
      <h2 id="sum-lei-h"><?php echo ka( 'lei_h2' ); ?></h2>
    </div>
    <div class="lei-sum glow">
      <?php ka_zone_plate(); ?>
      <span class="lei-ico lei-ico-b"><?php echo ka_icon( 'bubble' ); ?></span>
      <p><?php echo ka( 'home_lei_intro' ); ?> <?php echo esc_html( ka_t( 'Bist Du unsicher, was zu Dir passt? Im interaktiven Chat tippst Du ein paar Antworten an und siehst, was für Dich in Frage kommt.' ) ); ?></p>
      <div class="lei-btns">
        <a class="btn lei-btn lei-btn-main" href="<?php echo esc_url( ka_url( 'leistungen' ) ); ?>"><?php echo ka_icon( 'list', 'ico fillable' ); ?><span><?php echo esc_html( ka_t( 'Zur Liste' ) ); ?></span></a>
        <a class="btn lei-btn lei-btn-line" href="<?php echo esc_url( ka_url( 'leistungen' ) . '#chat-hilfe' ); ?>"><?php echo ka_icon( 'bubble' ); ?><span><?php echo esc_html( ka_t( 'Zum Chat' ) ); ?></span></a>
      </div>
    </div>
  </div>
</section>

<?php echo $div; ?>
<section class="sum sum-about" aria-labelledby="sum-about-h">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow"><a class="eyebrow-link" href="<?php echo esc_url( ka_url( 'ueber-mich' ) ); ?>"><?php echo ka( 'about_eyebrow' ); ?></a></p>
      <h2 id="sum-about-h"><?php echo ka( 'home_tl_h' ); ?></h2>
    </div>
  </div>
  <?php if ( $tl ) : $ti = array( 'cap', 'plane', 'microscope', 'face', 'hourglass' ); $tn = count( $tl ); $timg = ( 5 === $tn );
  $tu = static function ( $f ) { return esc_url( get_theme_file_uri( 'assets/' . $f ) ); };
  $turn = '<svg class="tl-turn" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12a8 8 0 1 1-2.3-5.6M20 4v4h-4"/></svg>';
  $pl = static function ( $t ) { return preg_replace( '/(Würzburg|München|Munich|Múnich|Valencia|Berlin|Berlín|Kreuzberg Ästhetik)/u', '<i class="pl">$1</i>', str_replace( ' / ', '<br>', esc_html( $t ) ) ); };
  $pl = static function ( $t ) use ( $pl ) { return preg_replace( '/\s+(<i class="pl">Valencia<\/i>)$/u', '<br>$1', $pl( $t ) ); };
  $bg = static function ( $f, $pos, $size = '' ) use ( $tu ) { return 'background-image:url(' . $tu( $f ) . ');background-position:' . $pos . ( $size ? ';background-size:' . $size : '' ); };
  ?>
  <div class="wrap tl-wrap">
    <?php if ( $timg ) : $gal = array(
      array( 'tl-wuerzburg.webp', '50% 42%', 'Würzburg' ),
      array( 'tl-muenchen.webp', '50% 30%', 'München' ),
      array( 'tl-valencia.webp', '0% 50%', 'Valencia' ),
      array( 'tl-gal-pathologie.webp', '50% 50%', ka_t( 'Pathologie' ) ),
      array( 'tl-gal-berlin.webp', '55% 45%', 'Berlin' ),
    ); ?>
    <ul class="ka-gal" aria-label="<?php echo esc_attr( ka_t( 'Stationen' ) ); ?>">
      <?php foreach ( $gal as $g ) : ?><li><span class="ka-gal-img" style="<?php echo esc_attr( $bg( $g[0], $g[1] ) ); ?>"></span><span class="ka-gal-t"><?php echo esc_html( $g[2] ); ?></span></li><?php endforeach; ?>
    </ul>
    <?php endif; ?>
    <ol class="tl" id="tl" style="--n:<?php echo (int) $tn; ?>">
      <?php foreach ( $tl as $i => $e ) :
        $last = ( $i === $tn - 1 );
        $node = $last ? '<span class="wmk wmk-node" aria-hidden="true"><span class="lg-s"></span><span class="lg-f"></span></span>' : ka_icon( $ti[ $i % count( $ti ) ] ) . '<span class="nf" aria-hidden="true">' . ka_icon( $ti[ $i % count( $ti ) ] ) . '</span>';
        if ( ! $timg ) : ?>
      <li><span class="node"><?php echo $node; ?></span><b><?php echo str_replace( ' / ', '<br>', esc_html( $e[0] ) ); ?></b><span><?php echo esc_html( $e[1] ); ?></span></li>
      <?php else : ?>
      <li class="ka-card <?php echo ( 0 === $i % 2 ) ? 'side-l' : 'side-r'; ?>" tabindex="0" role="button" aria-label="<?php echo esc_attr( trim( preg_replace( '/\s+/u', ' ', wp_strip_all_tags( str_replace( ' / ', ' ', $e[0] ) . ' ' . $e[1] ) ) ) . ': ' . ka_t( 'Bild zur Station zeigen' ) ); ?>"><span class="node"><?php echo $node; ?></span><div class="tl-front"><b><?php echo $pl( $e[0] ); ?></b><span><?php echo esc_html( $e[1] ); ?></span><?php if ( $last ) : ?><img class="tl-wm" alt="" src="<?php echo $tu( 'tl-wm.webp' ); ?>"><?php endif; ?><?php if ( ! $last ) : ?><span class="tl-wic" aria-hidden="true"><?php echo ka_icon( $ti[ $i % count( $ti ) ] ); ?></span><?php endif; ?><?php echo $turn; ?></div>
        <?php if ( 0 === $i ) : $cl = ka_t( 'Würzburg und München vergleichen' ); ?>
        <div class="tl-back n2"><span class="tl-cmp" style="--x:50%"><span class="tl-img cmp-a" style="<?php echo esc_attr( $bg( 'tl-wuerzburg.webp', '50% 42%' ) ); ?>"><em class="cmp-l">Würzburg</em></span><span class="tl-img cmp-b" style="<?php echo esc_attr( $bg( 'tl-muenchen.webp', '50% 30%' ) ); ?>"><em class="cmp-r">München</em></span><span class="cmp-bar" aria-hidden="true"><i></i></span><input class="cmp-range" type="range" min="0" max="100" value="50" aria-label="<?php echo esc_attr( $cl ); ?>"></span></div>
        <?php elseif ( 1 === $i ) : ?>
        <div class="tl-back n1"><span class="tl-img" style="<?php echo esc_attr( $bg( 'tl-valencia.webp', '0% 50%' ) ); ?>"><em>Valencia</em></span></div>
        <?php elseif ( 2 === $i ) : ?>
        <div class="tl-back n1"><span class="tl-img" style="<?php echo esc_attr( $bg( 'tl-pathologie.jpg', '0% 30%', 'cover' ) ); ?>"><em><?php echo esc_html( ka_t( 'Pathologie' ) ); ?></em></span></div>
        <?php elseif ( 3 === $i ) : ?>
        <div class="tl-back n1"><span class="tl-img" style="<?php echo esc_attr( $bg( 'tl-aesthetik.jpg', '60% 72%', 'cover' ) ); ?>"><em><?php echo esc_html( ka_t( 'Ästhetische Medizin' ) ); ?></em></span></div>
        <?php else : ?>
        <div class="tl-back n1"><span class="tl-img" style="<?php echo esc_attr( $bg( 'tl-kreuzberg.webp', '50% 60%' ) ); ?>"><img class="tl-logo" alt="" src="<?php echo $tu( 'tl-logo.webp' ); ?>"><em>Berlin-Kreuzberg</em></span></div>
        <?php endif; ?>
      </li>
      <?php endif; ?>
      <?php endforeach; ?>
    </ol>
  </div>
  <?php endif; ?>
</section>

<?php echo $div; ?>
<section class="sum sum-abl" aria-labelledby="sum-abl-h">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow"><a class="eyebrow-link" href="<?php echo esc_url( ka_url( 'ablauf' ) ); ?>"><?php echo ka( 'abl_eyebrow' ); ?></a></p>
      <h2 id="sum-abl-h"><?php echo ka( 'abl_h2' ); ?></h2>
    </div>
    <div class="sand-weg">
      <span class="sd-hinten" aria-hidden="true"><img class="sd-tag" src="<?php echo esc_url( get_theme_file_uri( 'assets/sanduhr-weg.webp' ) ); ?>" width="700" height="1241" alt="" loading="lazy"><img class="sd-nacht" src="<?php echo esc_url( get_theme_file_uri( 'assets/sanduhr-orange.webp' ) ); ?>" width="700" height="1241" alt="" loading="lazy"></span>
    <ol class="steps">
      <?php $si = array( 'bubble', 'talk', 'clipboard', 'document' ); foreach ( $steps as $i => $s ) : ?>
      <li<?php echo 0 === $i ? ' class="step-card"' : ''; ?>><span class="sico"><?php echo ka_icon( $si[ $i % count( $si ) ] ); ?></span><h3><?php $t = trim( preg_replace( '/^.*(?:&|\s[yY]\s)\s*/u', '', str_replace( "\xC2\xAD", '', $s[0] ) ) ); $t = esc_html( mb_strtoupper( mb_substr( $t, 0, 1 ) ) . mb_substr( $t, 1 ) ); echo ( 0 === $i ) ? '<a class="step-link" href="' . esc_url( ka_url( 'kontakt' ) ) . '"><span class="sl-t"><span class="sl-a">' . $t . '</span><span class="sl-k" aria-hidden="true">' . esc_html( ka_t( 'Kontakt' ) ) . '</span></span> <span class="cta-link" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg></span></a>' : $t; ?></h3><p><?php echo esc_html( $s[1] ); ?></p></li>
      <?php endforeach; ?>
    </ol>
    </div>
    <?php ka_home_faq(); ?>
  </div>
</section>

<?php ka_contact_band(); ?>
<?php
}

/** Über mich: Den Werdegang-Text nach den Stationen des Zeitstrahls gliedern.
 *  Jeder Satz wird der Station zugeordnet, deren kennzeichnende Wörter (Titel und Text der Station, ohne Wörter, die in mehreren Stationen vorkommen) er enthält.
 *  Ohne Treffer bleibt der Text unverändert. Der erste Absatz (Haltung der Praxis) bleibt als Zitat stehen. */
function ka_story_blocks( $html, $tl ) {
	if ( ! $tl || ! preg_match_all( '#<p>(.*?)</p>#us', $html, $m ) || count( $m[1] ) < 2 ) { return $html; }
	$stems = array(); $df = array();
	foreach ( $tl as $i => $e ) {
		$w = preg_split( '/[^\p{L}\p{N}]+/u', mb_strtolower( $e[0] . ' ' . $e[1] ), -1, PREG_SPLIT_NO_EMPTY );
		$set = array();
		foreach ( $w as $x ) {
			if ( ( mb_strlen( $x ) >= 6 ) || preg_match( '/^\d{4}$/', $x ) ) { $set[ mb_substr( $x, 0, 7 ) ] = true; }
		}
		$stems[ $i ] = array_keys( $set );
		foreach ( $stems[ $i ] as $x ) { $df[ $x ] = isset( $df[ $x ] ) ? $df[ $x ] + 1 : 1; }
	}
	foreach ( $stems as $i => $set ) { $stems[ $i ] = array_values( array_filter( $set, function ( $x ) use ( $df ) { return 1 === $df[ $x ]; } ) ); }
	$last = count( $tl ) - 1; $groups = array(); $any = false; $cur = null;
	foreach ( array_slice( $m[1], 1 ) as $pi => $para ) {
		foreach ( preg_split( '/(?<=[.!?])\s+/u', trim( $para ), -1, PREG_SPLIT_NO_EMPTY ) as $si => $sent ) {
			$low = mb_strtolower( wp_strip_all_tags( $sent ) ); $best = 0; $hit = array();
			foreach ( $stems as $i => $set ) {
				if ( $i === $last ) { continue; }
				$sc = 0; foreach ( $set as $x ) { if ( false !== mb_strpos( $low, $x ) ) { $sc++; } }
				if ( $sc > 0 && ! $hit ) { $best = $sc; $hit = array( $i ); }
			}
			if ( $hit ) { $any = true; $cur = $hit[0]; }
			$groups[] = array( null === $cur ? -1 : $cur, $sent, 0 === $si && $pi > 0 );
		}
	}
	if ( ! $any ) { return $html; }
	$out = ''; $open = null; $buf = '';
	$newp = false;
	$flush = function () use ( &$out, &$open, &$buf, &$newp, $tl ) {
		if ( '' === $buf ) { return; }
		if ( null === $open || $open < 0 ) { $out .= '<p>' . trim( $buf ) . '</p>'; }
		else { $t = str_replace( ' / ', ' ', $tl[ $open ][0] ); $out .= '<div class="st-block' . ( $newp ? ' st-newp' : '' ) . '" data-st="' . (int) $open . '">' . ka_station_icon( (int) $open, count( $tl ) ) . '<h4 class="st-h" aria-level="2">' . esc_html( $t ) . '</h4><p>' . trim( $buf ) . '</p>' . ka_station_back( (int) $open, count( $tl ) ) . '</div>'; }
		$buf = '';
	};
	foreach ( $groups as $g ) {
		if ( $g[0] !== $open ) { $flush(); $open = $g[0]; $newp = $g[2]; }
		$buf .= $g[1] . ' ';
	}
	$flush();
	/* Der erste Absatz (Haltung der Praxis) rückt ans Ende, auf die Höhe der letzten Station (Kreuzberg Ästhetik) – ohne Rahmen. */
	$t = str_replace( ' / ', ' ', $tl[ $last ][0] );
	$out .= '<div class="st-block st-last" data-st="' . (int) $last . '">' . ka_station_icon( $last, count( $tl ) ) . '<h4 class="st-h" aria-level="2">' . esc_html( $t ) . '</h4><p>' . trim( $m[1][0] ) . '</p>' . ka_station_back( $last, count( $tl ) ) . '</div>';
	return $out;
}

/* Bild einer Station (dasselbe wie in der Zeitleiste der Startseite): steht rechts in der Karte, Antippen vergrößert es */
function ka_station_back( $i, $n ) {
	if ( 5 !== $n ) { return ''; }
	$bg = static function ( $f, $pos, $size = '' ) { return esc_attr( 'background-image:url(' . esc_url( get_theme_file_uri( 'assets/' . $f ) ) . ');background-position:' . $pos . ( $size ? ';background-size:' . $size : '' ) ); };
	$bild = static function ( $f, $pos, $text, $size = '' ) use ( $bg ) { return '<span class="tl-img" style="' . $bg( $f, $pos, $size ) . '"><em>' . esc_html( $text ) . '</em></span>'; };
	if ( 0 === $i ) { $in = '<span class="tl-cmp" style="--x:50%"><span class="tl-img cmp-a" style="' . $bg( 'tl-wuerzburg.webp', '50% 42%' ) . '"><em class="cmp-l">Würzburg</em></span><span class="tl-img cmp-b" style="' . $bg( 'tl-muenchen.webp', '50% 30%' ) . '"><em class="cmp-r">München</em></span><span class="cmp-bar" aria-hidden="true"><i></i></span><input class="cmp-range" type="range" min="0" max="100" value="50" aria-label="' . esc_attr( ka_t( 'Würzburg und München vergleichen' ) ) . '"></span>'; }
	elseif ( 1 === $i ) { $in = $bild( 'tl-valencia.webp', '0% 50%', 'Valencia' ); }
	elseif ( 2 === $i ) { $in = $bild( 'tl-pathologie.jpg', '0% 30%', ka_t( 'Pathologie' ), 'cover' ); }
	elseif ( 3 === $i ) { $in = $bild( 'tl-aesthetik.jpg', '60% 72%', ka_t( 'Ästhetische Medizin' ), 'cover' ); }
	else { $in = $bild( 'tl-kreuzberg.webp', '50% 60%', 'Berlin-Kreuzberg' ); }
	return '<div class="st-back">' . $in . '</div><button type="button" class="st-um-knopf" data-zu="' . esc_attr( ka_t( 'Schließen' ) ) . '" data-dreh="' . esc_attr( ka_t( 'Bild zur Station zeigen' ) ) . '" aria-label="' . esc_attr( ka_t( 'Bild vergrößern' ) ) . '"><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4H4v5M15 4h5v5M9 20H4v-5M15 20h5v-5"/></svg></button>';
}

/* Stationssymbol im Textabschnitt, nur am Handy sichtbar (ab 701 px steht der Zeitstrahl daneben) */
function ka_station_icon( $i, $n ) {
	$ic = array( 'cap', 'plane', 'microscope', 'face', 'hourglass' );
	return '<span class="st-ico" aria-hidden="true">' . ( $i === $n - 1 ? '<span class="wmk wmk-node"><span class="lg-s"></span><span class="lg-f"></span></span>' : ka_icon( $ic[ $i % count( $ic ) ], 'ico fillable' ) ) . '</span>';
}

function ka_view_about() {
	// Über mich: dasselbe Porträt mit Hemd wie im Startbereich
	$portrait = get_theme_file_uri( 'assets/portrait-hero-natuerlich.webp' );
	?>
<section id="ueber-mich" class="sub-sec">
  <div class="wrap about">
    <?php $atl = ka_timeline(); if ( $atl ) : $ati = array( 'cap', 'plane', 'microscope', 'face', 'hourglass' ); ?>
    <div class="about-tl" id="about-tl" aria-hidden="true">
      <span class="about-tl-line"></span>
      <?php foreach ( $atl as $i => $e ) : ?>
      <span class="about-tl-node" style="--i:<?php echo (int) $i; ?>;--n:<?php echo (int) count( $atl ); ?>"><?php echo ( $i === count( $atl ) - 1 ) ? '<span class="wmk wmk-node" aria-hidden="true"><span class="lg-s"></span><span class="lg-f"></span></span>' : ka_icon( $ati[ $i % count( $ati ) ], 'ico fillable' ); ?></span>
      <?php endforeach; ?>
    </div>
    <?php endif; ?>
    <div class="pframe"><img class="portrait" src="<?php echo esc_url( $portrait ); ?>" width="2652" height="3750" alt="<?php echo esc_attr( ka_raw( 'portrait_alt' ) ); ?>"></div>
    <div>
      <div class="about-head">
        <p class="eyebrow"><?php echo ka( 'about_eyebrow' ); ?></p>
        <h1 class="about-h2 vh"><span><?php echo ka( 'about_h2' ); ?></span></h1>
        <p class="about-sub"><span><?php echo ka( 'hero_sub' ); ?></span></p>
        <div class="div about-div" aria-hidden="true"><span class="hgi"></span></div>
        <?php $quals = ka_lines( 'about_quals' ); if ( $quals ) : ?>
      <ul class="quals">
        <?php foreach ( $quals as $q ) : ?><li><?php echo ka_icon( 'shield' ); ?><span><?php echo esc_html( $q ); ?></span></li><?php endforeach; ?>
      </ul>
      <?php endif; ?>
      </div>
      <?php echo ka_story_blocks( preg_replace( '#^\s*<p>\s*Ich lebe und arbeite in Berlin-Kreuzberg\.?\s*</p>#u', '', ka_html( 'about_main' ), 1 ), ka_timeline() ); ?>
      <?php $pimg = ka_raw( 'about_practice_img' ); if ( '' !== $pimg ) : ?>
      <figure class="practice-img"><img src="<?php echo esc_url( $pimg ); ?>" alt="<?php echo esc_attr( ka_t( 'Praxis Kreuzberg Ästhetik' ) ); ?>" loading="lazy"></figure>
      <?php endif; ?>
      </div>
  </div>
  <div class="wrap about-values">
      <div class="phil-box" id="philosophie">
      <span class="sd-wz" aria-hidden="true"><img src="<?php echo esc_url( get_theme_file_uri( 'assets/sanduhr-wz.webp' ) ); ?>" width="500" height="886" alt="" loading="lazy"></span>
      <h3 class="about-h" aria-level="2"><?php echo ka( 'about_values_h' ); ?></h3>
      <p><?php echo ka( 'about_values_intro' ); ?></p>
      <?php
      $vals = array(); $plain = array();
      foreach ( ka_lines( 'about_values' ) as $v ) {
      	$p = array_map( 'trim', explode( '|', $v, 2 ) );
      	$parts = array_map( 'trim', explode( '&', $p[0], 2 ) );
      	if ( ! isset( $p[1] ) || '' === $p[1] ) { $plain[] = $p[0]; continue; }
      	$vals[] = array( 'name' => $p[0], 'tab' => $parts[0] . ( isset( $parts[1] ) ? ' …' : '' ), 'head' => isset( $parts[1] ) ? '… ' . $parts[1] : '', 'text' => isset( $p[1] ) ? $p[1] : '' );
      }
      ?>
      <div class="vlist">
        <?php foreach ( $vals as $i => $v ) : ?>
        <details class="vrow" id="wert-<?php echo (int) $i; ?>"<?php echo 0 === $i ? ' open' : ''; ?>>
          <summary><span class="vrow-ico"><?php echo ka_icon( ka_icon_for( $v['name'] ) ); ?></span><span class="vrow-t"><?php echo esc_html( $v['name'] ); ?></span><i aria-hidden="true"></i></summary>
          <p<?php echo 2 === $i ? ' style="position:relative;isolation:isolate"' : ''; ?>><?php if ( 2 === $i ) : ?><svg class="vrow-wm vrow-wm-flag" style="position:absolute;z-index:-1;left:0;top:0;width:100%;height:100%;opacity:.13;pointer-events:none;-webkit-mask-image:linear-gradient(to bottom,transparent,#000 30%);mask-image:linear-gradient(to bottom,transparent,#000 30%)" viewBox="0 0 36 24" preserveAspectRatio="none" aria-hidden="true"><path fill="#e40303" d="M0 0h36v4H0z"/><path fill="#ff8c00" d="M0 4h36v4H0z"/><path fill="#ffed00" d="M0 8h36v4H0z"/><path fill="#008026" d="M0 12h36v4H0z"/><path fill="#004dff" d="M0 16h36v4H0z"/><path fill="#750787" d="M0 20h36v4H0z"/></svg><?php endif; ?><?php echo ka_mark( esc_html( $v['text'] ) ); ?></p>
          
        </details>
        <?php endforeach; ?>
      </div>
      </div>
  </div>
</section>



<?php
}

function ka_view_services() {
	?>
<section id="leistungen" class="sub-sec">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow"><?php echo ka( 'lei_eyebrow' ); ?></p>
      <h1 class="vh"><?php echo ka( 'lei_h2' ); ?></h1>
      <p><?php echo ka( 'lei_intro' ); ?></p>
    </div>
    <details class="all" id="preisliste" open>
      <summary tabindex="-1"><?php echo ka( 'all_summary' ); ?><span class="tinfo-btn all-info" role="button" tabindex="0" aria-expanded="false" aria-controls="lei-note" aria-label="<?php echo esc_attr( ka_t( 'Hinweis zu den Preisen' ) ); ?>">i</span></summary>
      <p class="note all-note" id="lei-note" hidden><?php echo ka( 'lei_note' ); ?></p>
      <div class="search" id="suche">
        <button class="search-toggle" type="button" aria-label="<?php echo esc_attr( ka_t( 'Behandlung suchen' ) ); ?>" aria-expanded="false" aria-controls="preissuche"><?php echo ka_icon( 'search' ); ?></button>
        <label for="preissuche" class="screen-reader-text"><?php echo esc_html( ka_t( 'Behandlung suchen' ) ); ?></label>
        <input id="preissuche" type="search" placeholder="<?php echo esc_attr( ka_t( 'Behandlung suchen, z. B. Peeling oder Filler' ) ); ?>" autocomplete="off">
      </div>
      <p id="nohit" role="status" hidden><?php echo esc_html( ka_t( 'Dazu finde ich nichts in der Liste. Schreibe mir gern, ich helfe Dir weiter.' ) ); ?></p>
      <div class="groups">
      <?php $lon_grp = null; foreach ( ka_groups() as $g ) : if ( $g['deep'] && ! $g['rows'] ) { $lon_grp = $g; continue; }
        $ka_gt = mb_strtolower( $g['title'] ); $ka_gid = ka_is_pkg( $g['title'] ) ? 'pakete' : ( preg_match( '/filler|relleno/u', $ka_gt ) ? 'face' : ( false !== strpos( $ka_gt, 'neuro' ) ? 'wave' : ( preg_match( '/haut|skin|piel/u', $ka_gt ) ? 'leaf' : 'g' ) ) ); ?>
        <article id="grp-<?php echo esc_attr( $ka_gid ); ?>" class="grp<?php echo $g['deep'] ? ' deep glow' : ''; ?><?php echo ( $g['wide'] && ! ka_is_pkg( $g['title'] ) ) ? ' wide' : ''; ?>">
          
          <?php
          $ka_t = mb_strtolower( $g['title'] );
          $ka_ti = 'layers';
          if ( preg_match( '/filler|relleno/u', $ka_t ) ) { $ka_ti = 'face'; }
          elseif ( false !== strpos( $ka_t, 'neuro' ) ) { $ka_ti = 'wave'; }
          elseif ( preg_match( '/haut|skin|piel/u', $ka_t ) ) { $ka_ti = 'leaf'; }
          ?><span class="grp-sym" aria-hidden="true"><?php echo ka_icon( $ka_ti, 'ico' ); ?></span><span class="tag"><?php echo ka_icon( $ka_ti, 'ico tag-ico' ); ?><?php echo esc_html( $g['tag'] ); ?></span>
          <h3 aria-level="2"><?php echo esc_html( $g['title'] ); ?></h3>
          <?php if ( $g['desc'] ) : ?><p class="about-g"><?php echo ka_mark( esc_html( implode( ' ', $g['desc'] ) ) ); ?></p><?php endif; ?>
          <?php if ( $g['rows'] ) : ?>
          <?php
          $blocks = array(); $cur = array( 'h' => '', 'rows' => array() );
          foreach ( $g['rows'] as $r ) {
          	if ( ! empty( $r[3] ) ) { if ( $cur['h'] || $cur['rows'] ) { $blocks[] = $cur; } $cur = array( 'h' => $r[3], 'rows' => array() ); continue; }
          	$cur['rows'][] = $r;
          }
          $blocks[] = $cur;
          foreach ( $blocks as $bl ) : ?>
          <?php $hinfo = $bl['h'] ? ka_treat_find( $bl['h'] ) : null; ?>
          <div class="subgrp<?php echo $bl['h'] ? ' has-h' : ''; ?>">
            <?php if ( $bl['h'] ) : ?><h4 class="subgrp-h" aria-level="3"><?php echo esc_html( $bl['h'] ); ?><?php if ( $hinfo ) : ?><button type="button" class="tinfo-btn" aria-expanded="false" aria-label="<?php echo esc_attr( ka_t( 'Infos zu' ) ); ?> <?php echo esc_attr( $bl['h'] ); ?>">i</button><template class="tinfo-tpl"><?php echo ka_treat_box( $hinfo ); ?></template><?php endif; ?></h4>
            <?php endif; ?>
            <?php if ( ! $bl['h'] && ka_is_pkg( $g['title'] ) ) : ?><p class="pk-note"><?php echo esc_html( ka_t( 'Eine Auswahl:' ) ); ?></p><?php endif; ?>
            <table><tbody>
            <?php foreach ( $bl['rows'] as $r ) : $part = 0 === strpos( $r[0], '+ ' ); if ( $part ) { $r[0] = substr( $r[0], 2 ); } $rinfo = $hinfo ? null : ka_treat_find( $r[0] ); ?>
            <?php $cls = trim( ( $part ? 'row-part ' : '' ) . ( '' === $r[1] ? 'row-top ' : '' ) . ( preg_match( '/^(jede\s+weitere|weitere|each\s+additional|additional|more|cada\s+zona\s+adicional|m[aá]s)\b/iu', $r[0] ) ? 'row-sub' : '' ) ); ?><tr<?php echo $cls ? ' class="' . $cls . '"' : ''; ?>><td><?php echo ka_row_label( $r[0], $rinfo ? '<button type="button" class="tinfo-btn" aria-expanded="false" aria-label="' . esc_attr( ka_t( 'Infos zu' ) . ' ' . trim( preg_replace( '/\s*\(.*$/u', '', $r[0] ) ) ) . '">i</button><template class="tinfo-tpl">' . ka_treat_box( $rinfo ) . '</template>' : '' ); ?></td><td class="pr<?php echo '' === $r[1] || preg_match( '/\d/', $r[1] ) ? '' : ' pr-note'; ?>"><?php echo esc_html( $r[1] ); ?><?php echo $r[2] ? '<s>' . esc_html( $r[2] ) . '</s>' : ''; ?></td></tr>
            <?php endforeach; ?>
            </tbody></table>
          </div>
          <?php endforeach; ?>
          <?php endif; ?>
        </article>
      <?php endforeach; ?>
      </div>
      <?php if ( $lon_grp ) : ?>
      <div class="div lon-div" aria-hidden="true"><span class="hgi"></span></div>
      <div class="lon-box lon-services r-hyb">
        <span class="lon-wm" aria-hidden="true"><?php echo ka_icon( 'lotus', 'ico' ); ?></span>
        <?php if ( $lon_grp['tag'] ) : ?><span class="lon-tag"><?php echo ka_icon( 'lotus', 'ico tag-ico' ); ?><?php echo esc_html( $lon_grp['tag'] ); ?></span><?php endif; ?>
        <h3 class="lon-h" aria-level="2"><?php echo esc_html( $lon_grp['title'] ); ?></h3>
        <?php if ( $lon_grp['desc'] ) : ?><p><?php echo ka_mark( esc_html( implode( ' ', $lon_grp['desc'] ) ) ); ?></p><?php endif; ?>
        <p class="lon-cta"><?php echo ka( 'about_lon_cta' ); ?></p>
      </div>
      <?php endif; ?>
    </details>
    <div class="wrap divwrap" aria-hidden="true"><div class="div"><span class="hgi"></span></div></div>
    <div class="chat-help" id="chat-hilfe">
      <h3 class="chat-h" aria-level="2"><?php echo ka( 'chat_h' ); ?></h3>
      <div class="chat-window">
        <div class="chat-top"><span class="cav" aria-hidden="true"></span><span class="chat-who"><span class="chat-line"><a class="chat-name" href="<?php echo esc_url( ka_url( 'ueber-mich' ) ); ?>"><b><?php echo ka( 'chat_name' ); ?></b></a><span class="chat-von"> <?php echo esc_html( ka_t( 'von' ) ); ?> <?php echo ka( 'brand' ); ?></span></span><small><?php echo ka( 'chat_role' ); ?></small></span><a class="chat-home" href="<?php echo esc_url( ka_home() ); ?>" aria-label="<?php echo esc_attr( ka_t( 'Zur Startseite' ) ); ?>"></a></div>
        <p class="chat-auto"><?php echo ka( 'chat_auto' ); ?></p>
        <div class="chat" id="chat" role="log" aria-live="polite" aria-relevant="additions"></div>
        <div class="chat-input"><div class="chat-chips" id="chat-chips"><span class="chat-ph"><?php echo esc_html( ka_t( 'Wähle eine Antwort …' ) ); ?></span></div><button type="button" class="chat-book" id="chat-book" aria-label="<?php echo ka( 'chat_book_label' ); ?>" title="<?php echo ka( 'chat_book_label' ); ?>"><svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg><span class="chat-book-t" aria-hidden="true"><?php echo esc_html( ka_t( 'Termin' ) ); ?></span><span class="chat-tip"><?php echo ka( 'chat_book_label' ); ?></span></button></div>
      </div>
    </div>
  </div>
</section>

<?php
}

/* Ablaufseite: Kurzname eines Schritts (hinter dem „&“) und Beschriftung seines Knopfs */
function ka_step_short( $title ) {
	$t = trim( preg_replace( '/^.*(?:&|\s[yY]\s)\s*/u', '', str_replace( "\xC2\xAD", '', $title ) ) );
	return mb_strtoupper( mb_substr( $t, 0, 1 ) ) . mb_substr( $t, 1 );
}
function ka_step_label( $i ) {
	$l = array( ka_t( 'Kontakt' ), ka_t( 'Vorbereitung' ), ka_t( 'Behandlungen' ), ka_t( 'Nachsorge' ) );
	return isset( $l[ $i ] ) ? $l[ $i ] : ka_t( 'Mehr' );
}
function ka_group_icon( $title ) {
	$t = mb_strtolower( $title );
	if ( preg_match( '/filler|relleno/u', $t ) ) { return 'face'; }
	if ( false !== strpos( $t, 'neuro' ) ) { return 'wave'; }
	if ( preg_match( '/haut|skin|piel/u', $t ) ) { return 'leaf'; }
	return 'layers';
}
/* Ablaufseite: eine Behandlungskarte als Aufklappzeile, mit Beschreibung und Preisen aus derselben Liste wie die Seite „Behandlungen“ */
function ka_abl_group( $g ) {
	?>
      <details name="abl-beh"><summary><span class="faq-ico" aria-hidden="true"><?php echo ka_icon( ka_group_icon( $g['title'] ), 'ico' ); ?></span><span class="faq-q"><?php echo esc_html( $g['title'] ); ?></span></summary><div class="abl-grp">
      <?php if ( $g['desc'] ) : ?><p><?php echo ka_mark( esc_html( implode( ' ', $g['desc'] ) ) ); ?></p><?php endif; ?>
      <?php $offen = false; foreach ( $g['rows'] as $r ) :
      	if ( ! empty( $r[3] ) ) { if ( $offen ) { echo '</tbody></table>'; $offen = false; } echo '<h4>' . esc_html( $r[3] ) . '</h4>'; continue; }
      	if ( ! $offen ) { echo '<table><tbody>'; $offen = true; }
      	$teil = 0 === strpos( $r[0], '+ ' ); ?>
        <tr<?php echo $teil ? ' class="abl-teil"' : ''; ?>><td><?php echo esc_html( $r[0] ); ?></td><td><?php echo esc_html( $r[1] ); ?></td></tr>
      <?php endforeach; if ( $offen ) { echo '</tbody></table>'; } ?>
      </div></details>
<?php
}

function ka_view_process() {
	?>
<section id="ablauf" class="sub-sec">
  <div class="wrap">
    <div class="intro abl-intro">
      <span class="sd-abl" aria-hidden="true"><img src="<?php echo esc_url( get_theme_file_uri( 'assets/sanduhr-wz.webp' ) ); ?>" width="500" height="886" alt="" loading="lazy"></span>
      <div class="abl-txt">
        <p class="eyebrow"><?php echo ka( 'abl_eyebrow' ); ?></p>
        <h1 class="vh"><?php echo ka( 'abl_h2' ); ?></h1>
        <p class="abl-lead"><?php echo ka( 'abl_intro' ); ?></p>
      </div>
    </div>
    <div class="abl-split">
    <div class="abl-links">
    <span class="abl-sd" aria-hidden="true"><img class="sd-tag" src="<?php echo esc_url( get_theme_file_uri( 'assets/sanduhr-ganz-blau.webp' ) ); ?>" width="760" height="1500" alt="" loading="lazy"><img class="sd-nacht" src="<?php echo esc_url( get_theme_file_uri( 'assets/sanduhr-ganz-orange.webp' ) ); ?>" width="760" height="1500" alt="" loading="lazy"></span>
    <ol class="steps">
      <?php $si = array( 'bubble', 'talk', 'clipboard', 'document' ); foreach ( ka_steps() as $i => $s ) : ?>
      <li class="<?php echo ( 1 === $i || 2 === $i ) ? 'same-day-step' : ( 0 === $i ? 'step-card' : '' ); ?>"><span class="sico"><?php echo ka_icon( $si[ $i % count( $si ) ] ); ?></span><h3 aria-level="2"><span class="abl-lang"><?php echo esc_html( $s[0] ); ?></span><span class="abl-kurz"><?php echo esc_html( ka_step_short( $s[0] ) ); ?></span></h3><p><?php echo esc_html( $s[1] ); ?></p><?php if ( 1 === $i ) : ?><button type="button" class="tinfo-btn sd-i" aria-expanded="false" aria-label="<?php echo esc_attr( ka_t( 'Hinweis zu Erstgespräch und Behandlung' ) ); ?>">i</button><template class="tinfo-tpl"><div class="tinfo-in"><p class="tinfo-what"><?php echo ka( 'abl_same_day' ); ?></p></div></template><?php endif; ?><button type="button" class="abl-k" aria-expanded="false" aria-controls="abl-d-<?php echo (int) $i; ?>"><span><?php echo esc_html( ka_step_label( $i ) ); ?></span> <span class="abl-pf" aria-hidden="true">+</span></button></li>
      <?php endforeach; ?>
    </ol>
    </div>
    <div class="abl-panel"><div class="abl-scroll">
    <?php $st = ka_steps(); $kopf = static function ( $i ) use ( $st ) { if ( isset( $st[ $i ] ) ) { echo '<h3 class="abl-kopf" aria-level="2">' . esc_html( $st[ $i ][0] ) . '</h3><p class="abl-kopf">' . esc_html( $st[ $i ][1] ) . '</p>'; } }; ?>
    <div class="abl-d" id="abl-d-0">
      <?php $kopf( 0 ); ?>
      <h3 class="abl-ptitel" aria-level="2"><?php echo esc_html( ka_t( 'Kontakt' ) ); ?></h3>
      <p class="abl-btns">
        <a class="btn hero-main kon-wa" href="<?php echo esc_attr( ka_sms_href() ); ?>"><?php echo ka_icon( 'whatsapp', 'ico' ); ?><span>WhatsApp</span></a>
        <a class="btn hero-main" href="<?php echo esc_attr( ka_mail_href() ); ?>"><?php echo ka_icon( 'mail', 'ico' ); ?><span><?php echo esc_html( ka_t( 'E-Mail' ) ); ?></span></a>
      </p>
      <?php ka_contact_form( 'ablauf' ); ?>
    </div>
    <div class="abl-d" id="abl-d-1">
      <?php $kopf( 1 ); ?>
      <p class="abl-tag"><?php echo ka( 'abl_same_day' ); ?></p>
    <?php $cl_items = ka_lines( 'check_items' ); ?>
    <div class="check" id="checkliste">
      
      <h3 aria-level="2"><?php echo ka( 'check_h3' ); ?></h3>
      <p><?php echo ka( 'check_intro' ); ?></p>
      <div class="ck-liste">
        <?php foreach ( $cl_items as $i => $c ) : ?>
        <div class="ck-zeile"><label for="c<?php echo (int) $i + 1; ?>"><input id="c<?php echo (int) $i + 1; ?>" type="checkbox"><span><?php echo esc_html( $c ); ?></span></label></div>
        <?php endforeach; ?>
      </div>
      <div class="ck-acts">
        <a class="btn ck-btn ck-dl" download href="<?php echo esc_url( get_theme_file_uri( 'assets/erstgespraech-checkliste.pdf' ) ); ?>"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg><?php echo esc_html( ka_t( 'Liste als PDF' ) ); ?></a>
      </div>
      <p class="ck-hint"><?php echo esc_html( ka_t( 'Das PDF kannst Du am Computer ausfüllen oder ausdrucken und von Hand ausfüllen.' ) ); ?></p>
    </div>
    </div>
    <div class="abl-d" id="abl-d-2">
      <?php $kopf( 2 ); ?>
      <h3 class="abl-ptitel" aria-level="2"><?php echo esc_html( ka_t( 'Behandlungen' ) ); ?></h3>
      <div class="faq abl-akk"><?php foreach ( ka_groups() as $g ) { ka_abl_group( $g ); } ?></div>
      <p class="abl-note"><?php echo ka( 'lei_note' ); ?></p>
      <p class="abl-mehr-link"><a href="<?php echo esc_url( ka_url( 'leistungen' ) ); ?>"><?php echo esc_html( ka_t( 'Alle Behandlungen ansehen' ) ); ?> &rarr;</a></p>
    </div>
    <div class="abl-d" id="abl-d-3">
      <?php $kopf( 3 ); ?>
      <h3 class="abl-ptitel" aria-level="2"><?php echo esc_html( ka_t( 'Nachsorge' ) ); ?></h3>
      <p><?php echo esc_html( ka_t( 'Hier folgen die Hinweise zur Nachsorge für jede Behandlung zum Nachlesen und Herunterladen.' ) ); ?></p>
      <div class="abl-ns"><?php foreach ( ka_groups() as $g ) : if ( ! $g['rows'] || ka_is_pkg( $g['title'] ) ) { continue; } ?><div class="abl-nz"><span class="faq-ico" aria-hidden="true"><?php echo ka_icon( ka_group_icon( $g['title'] ), 'ico' ); ?></span><span class="abl-ns-t"><?php echo esc_html( $g['title'] ); ?></span><span class="abl-ns-s"><?php echo esc_html( ka_t( 'folgt' ) ); ?></span></div><?php endforeach; ?></div>
    </div>
    </div></div>
    </div>
  </div>
</section>

<div class="wrap divwrap" aria-hidden="true"><div class="div"><span class="hgi"></span></div></div>
<?php
	ka_view_faq();
}

/** Seite: Info (Muskelatlas). */
function ka_view_info() {
	?>
<section class="sub-sec info-intro">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow"><?php echo esc_html( ka_t( 'Muskelatlas' ) ); ?></p>
      <h1 class="vh"><?php echo esc_html( ka_t( 'Anatomie zum Nachschauen' ) ); ?></h1>
      <p><?php echo esc_html( preg_replace( '/\s*[^.!?]+[.!?]$/u', '', ka_t( 'Hier findest Du den Muskelatlas: eine kleine, interaktive Reise durch die Muskeln von Gesicht und Hals. Tippe einen Muskel an und sieh, wo er liegt und was er bewegt. Das ist reine Information und keine Behandlungsempfehlung.' ) ) ); ?></p>
    </div>
  </div>
</section>
<?php
	ka_atlas();
}

/** Eine Frage der Fragenliste. */
function ka_faq_item( $i, $qa, $name, $open = false ) {
	$ic = array( 'question', 'shield', 'clipboard', 'heart', 'bubble', 'leaf' );
	?>
      <details name="<?php echo esc_attr( $name ); ?>"<?php echo $open ? ' open' : ''; ?>><summary><span class="faq-ico" aria-hidden="true"><?php echo ka_icon( $ic[ $i % 6 ], 'ico fillable' ); ?></span><span class="faq-q"><?php echo esc_html( $qa[0] ); ?></span></summary><p><?php echo ka_mark( esc_html( $qa[1] ) ); ?></p></details>
<?php
}

/** Startseite: neben dem Ablauf ein paar Fragen aus der Ablaufseite, mit dem Verweis auf alle. */
function ka_home_faq() {
	$wahl = array( 'Wie bekomme ich einen Termin?', 'Was passiert im Erstgespräch?', 'Wird direkt behandelt?', 'Übernimmt die Krankenkasse die Kosten?' );
	// Die Auswahl hängt an den deutschen Fragen; die Übersetzungen haben dieselbe Reihenfolge.
	$vorher = isset( $GLOBALS['ka_lang'] ) ? $GLOBALS['ka_lang'] : null;
	$GLOBALS['ka_lang'] = 'de';
	$nr = array();
	foreach ( ka_faq() as $i => $qa ) { if ( in_array( $qa[0], $wahl, true ) ) { $nr[] = $i; } }
	if ( null === $vorher ) { unset( $GLOBALS['ka_lang'] ); } else { $GLOBALS['ka_lang'] = $vorher; }
	$fragen = ka_faq();
	if ( ! $nr ) { $nr = array_slice( array_keys( $fragen ), 0, 4 ); }
	?>
    <div class="r-faq"><h3><?php echo esc_html( ka_t( 'Gut zu wissen' ) ); ?></h3><div class="faq">
      <?php foreach ( $nr as $i ) { if ( isset( $fragen[ $i ] ) ) { ka_faq_item( $i, $fragen[ $i ], 'ka-faq-start' ); } } ?>
    </div><p class="r-faq-mehr"><a href="<?php echo esc_url( ka_url( 'ablauf' ) . '#fragen' ); ?>"><?php echo esc_html( ka_t( 'Alle Fragen ansehen' ) ); ?></a></p></div>
<?php
}

function ka_view_faq() {
	?>
<section id="fragen" class="sub-sec">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow"><?php echo ka( 'faq_eyebrow' ); ?></p>
      <h2><?php echo ka( 'faq_h2' ); ?></h2>
    </div>
    <div class="faq">
      <?php foreach ( ka_faq() as $i => $qa ) { ka_faq_item( $i, $qa, 'ka-faq', 0 === $i ); } ?>
    </div>
  </div>
</section>

<?php
}

/** Das Kontaktformular (Kontaktseite und Ablaufseite). $back = Seite, auf die nach dem Absenden zurückgeleitet wird. */
function ka_contact_form( $back ) {
	$ka = isset( $_GET['ka'] ) ? sanitize_key( wp_unslash( $_GET['ka'] ) ) : '';
	?>
    <form id="contact-form" method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>">
      <input type="hidden" name="action" value="ka_contact">
      <input type="hidden" name="ka_lang" value="<?php echo esc_attr( ka_lang() ); ?>">
      <input type="hidden" name="ka_back" value="<?php echo esc_url( ka_url( $back ) ); ?>">
      <?php wp_nonce_field( 'ka_contact', 'ka_nonce' ); $ka_t = time(); ?>
      <input type="hidden" name="ka_ts" value="<?php echo esc_attr( $ka_t . '.' . wp_hash( 'ka_ts|' . $ka_t ) ); ?>">
      <p id="note" class="form-note<?php echo ( 'sent' === $ka || 'check' === $ka ) ? ' ok' : ( $ka ? ' err' : '' ); ?>" role="status" tabindex="-1"<?php echo $ka ? '' : ' hidden'; ?>><?php echo 'sent' === $ka ? ka( 'kon_ok' ) : ( 'check' === $ka ? ka( 'kon_check' ) : ( $ka ? ka( 'kon_err' ) : '' ) ); ?></p>
      <div class="hp" aria-hidden="true"><label><?php echo esc_html( ka_t( 'Bitte leer lassen' ) ); ?><input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <label for="vorname"><?php echo esc_html( ka_t( 'Vorname' ) ); ?><input id="vorname" name="vorname" autocomplete="given-name" required></label>
      <label for="nachname"><?php echo esc_html( ka_t( 'Nachname' ) ); ?><input id="nachname" name="nachname" autocomplete="family-name" required></label>
      <label class="full" for="email"><?php echo esc_html( ka_t( 'E-Mail' ) ); ?><input id="email" name="email" type="email" autocomplete="email" required></label>
      <label class="full" for="nachricht"><?php echo esc_html( ka_t( 'Deine Nachricht' ) ); ?><textarea id="nachricht" name="nachricht" required></textarea></label>
      <label class="full consent" for="consent"><input id="consent" name="consent" value="1" type="checkbox" required><span><?php echo ka( 'kon_consent' ); ?></span></label>
      <div class="full"><button class="btn deep" type="submit"><?php echo ka( 'kon_send' ); ?></button><button type="button" class="tinfo-btn" aria-expanded="false" aria-label="<?php echo esc_attr( ka_t( 'Hinweis zur Übermittlung' ) ); ?>">i</button><template class="tinfo-tpl"><div class="tinfo-in"><p class="tinfo-what"><?php echo esc_html( ka_t( 'Deine Angaben werden direkt über meinen eigenen Server übermittelt.' ) ); ?></p></div></template></div>
    </form>
<?php
}

function ka_view_contact() {
	$sms = esc_attr( ka_sms_href() );
	$ka  = isset( $_GET['ka'] ) ? sanitize_key( wp_unslash( $_GET['ka'] ) ) : '';
	?>
<section id="kontakt" class="sub-sec">
  <div class="wrap contact">
    <div class="txt">
      <p class="eyebrow"><?php echo ka( 'kon_eyebrow' ); ?></p>
      <h1 class="vh"><?php echo ka( 'kon_h2' ); ?></h1>
      <p><?php echo ka( 'kon_text' ); ?></p>
      <p class="sum-contact kon-page-btns">
        <a class="btn hero-main" href="<?php echo esc_attr( ka_mail_href() ); ?>"><?php echo ka_icon( 'mail', 'ico fillable' ); ?><span><?php echo esc_html( ka_t( 'E-Mail' ) ); ?></span></a>
        <a class="btn hero-main kon-wa" href="<?php echo $sms; ?>"><?php echo ka_icon( 'whatsapp', 'ico fillable' ); ?><span>WhatsApp</span></a>
      </p>
    </div>
    <div class="div contact-div" aria-hidden="true"><span class="hgi"></span></div>
    <?php ka_contact_form( 'kontakt' ); ?>
  </div>
</section>
<?php
}

function ka_view_legal() {
	?>
<div class="wrap legal-wrap">
  <?php while ( have_posts() ) : the_post(); ?>
  <article class="legal-card">
    <h1><?php the_title(); ?></h1>
    <?php if ( 'de' !== ka_lang() ) : ?><p class="legal-lang-note"><?php echo esc_html( ka_t( 'Rechtlich verbindlich ist die deutsche Fassung.' ) ); ?></p><?php endif; ?>
    <?php
	// Doppelte Überschrift vermeiden: Steht der Seitentitel schon am Anfang des Textes, wird er dort entfernt.
	$content = apply_filters( 'the_content', get_the_content() );
	// Impressum und Datenschutz kommen aus dem Theme (inc/legal/). Wer den Text lieber in der WordPress-Seite pflegt, setzt KA_LEGAL_BUNDLED in functions.php auf false; dann gilt der Seiteninhalt und der mitgelieferte Text greift nur bei leerer Seite.
	if ( ( defined( 'KA_LEGAL_BUNDLED' ) && KA_LEGAL_BUNDLED ) || '' === trim( wp_strip_all_tags( $content ) ) ) {
		$tl = mb_strtolower( get_the_title() );
		$fn = false !== strpos( $tl, 'impressum' ) ? 'impressum' : ( false !== strpos( $tl, 'datenschutz' ) ? 'datenschutz' : '' );
		$fp = $fn ? get_theme_file_path( 'inc/legal/' . $fn . '.html' ) : '';
		if ( $fp && file_exists( $fp ) ) {
			$content = (string) file_get_contents( $fp );
			if ( ! ( defined( 'KA_DRAFT' ) && KA_DRAFT ) ) { $content = preg_replace( '/\s*\[[^\]\[]+\]/u', '', $content ); }
		}
	}
	if ( preg_match( '#^\s*<h[1-4][^>]*>(.*?)</h[1-4]>#is', $content, $m ) && mb_strtolower( trim( wp_strip_all_tags( $m[1] ) ) ) === mb_strtolower( trim( get_the_title() ) ) ) {
		$content = preg_replace( '#^\s*<h[1-4][^>]*>.*?</h[1-4]>#is', '', $content, 1 );
	}
	echo $content; // phpcs:ignore WordPress.Security.EscapeOutput
	?>
  </article>
  <?php endwhile; ?>
</div>
<?php
}

/** Zeilenname der Preisliste: Erklärungen (Klammer am Ende, "innerhalb …") klein und grau darunter. */
function ka_row_label( $s, $after = '' ) {
	/* Zusätze wie ", pro Bereich" oder "/ Masseter" erscheinen klein und grau unter dem Namen */
	if ( preg_match( '/^(.*?)\s*,\s*((?:pro|per|por)\b.*)$/u', $s, $m ) || preg_match( '/^(.*?)\s+\/\s+(Masseter|Masetero)$/u', $s, $m ) ) {
		return esc_html( $m[1] ) . $after . '<small class="ex">' . esc_html( $m[2] ) . '</small>';
	}
	if ( preg_match( '/^(.*?)\s+(z\. B\. .*|e\.g\. .*|p\. ej\. .*|innerhalb\b.*|within\b.*|en un plazo\b.*|im Abstand\b.*|\([^()]*\))$/u', $s, $m ) ) {
		$ex = trim( $m[2], '() ' );
		/* Produktbeispiele (z. B. Radiesse®): der Info-Knopf steht hinter dem Beispiel in der zweiten Zeile */
		if ( preg_match( '/^(z\. B\.|e\.g\.|p\. ej\.)/u', $ex ) ) {
			return esc_html( $m[1] ) . '<small class="ex">' . esc_html( $ex ) . $after . '</small>';
		}
		return esc_html( $m[1] ) . $after . '<small class="ex">' . esc_html( $ex ) . '</small>';
	}
	return esc_html( $s ) . $after;
}

/** Ist das die Paket-Gruppe? (alle Sprachen) */
function ka_is_pkg( $title ) { return (bool) preg_match( '/^(pakete|packages|paquetes)$/iu', trim( $title ) ); }
