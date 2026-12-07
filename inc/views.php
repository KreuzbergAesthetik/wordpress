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
        array( 'contact', ka_url( 'kontakt' ), ka( 'kon_eyebrow' ) ),
      ) as $it ) : ?><a href="<?php echo esc_url( $it[1] ); ?>"<?php echo ( $ka_cur === $it[0] ) ? ' aria-current="page"' : ''; ?>><?php echo $it[2]; ?></a><?php endforeach; ?>
    </div>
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
      array( 'contact', ka_url( 'kontakt' ), ka( 'kon_eyebrow' ) ),
    );
    foreach ( $ka_items as $it ) :
      ?><a href="<?php echo esc_url( $it[1] ); ?>"<?php echo ( $ka_cur === $it[0] ) ? ' aria-current="page"' : ''; ?>><?php echo $it[2]; ?></a>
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
      <button type="button" role="radio" aria-checked="false" data-v="light"><?php echo ka_icon( 'sun' ); ?><span><?php echo esc_html( ka_t( 'Hell' ) ); ?></span></button>
      <button type="button" role="radio" aria-checked="false" data-v="dark"><?php echo ka_icon( 'moon' ); ?><span><?php echo esc_html( ka_t( 'Dunkel' ) ); ?></span></button>
      <button type="button" role="radio" aria-checked="false" data-v="auto"><?php echo ka_icon( 'device' ); ?><span><?php echo esc_html( ka_t( 'Gerät' ) ); ?></span></button>
    </div>
  </div>
  <div class="lang-control">
    <span class="ac-label" id="lang-label"><?php echo esc_html( ka_t( 'Sprache' ) ); ?></span>
    <div class="seg seg-lang" role="group" aria-labelledby="lang-label">
      <?php foreach ( ka_langs() as $lc => $ln ) : ?><a class="<?php echo ka_lang() === $lc ? 'on' : ''; ?>" href="<?php echo esc_url( ka_url_in( $lc, ka_current_slug() ) ); ?>" hreflang="<?php echo esc_attr( $lc ); ?>" lang="<?php echo esc_attr( $lc ); ?>" title="<?php echo esc_attr( $ln ); ?>"<?php echo ka_lang() === $lc ? ' aria-current="true"' : ''; ?>><?php echo esc_html( strtoupper( $lc ) ); ?></a><?php endforeach; ?>
    </div>
  </div>
  <label class="calm-control"><span class="calm-t"><?php echo esc_html( ka_t( 'Animationen' ) ); ?></span><span class="calm-state" aria-hidden="true" data-on="<?php echo esc_attr( ka_t( 'An' ) ); ?>" data-off="<?php echo esc_attr( ka_t( 'Aus' ) ); ?>"></span><span class="calm-sw"><input type="checkbox" id="ka-calm" aria-label="<?php echo esc_attr( ka_t( 'Animationen reduzieren' ) ); ?>"><i class="sw" aria-hidden="true"></i></span></label>
  <div class="wmk side-wm" aria-hidden="true"><span class="lg-s"></span><span class="lg-f"></span></div>
  <div class="side-contact">
    <a class="btn btn-wa-ico side-form" href="<?php echo $sms; ?>" aria-label="<?php echo esc_attr( ka_raw( 'msg_label' ) ); ?>"><?php echo ka_icon( 'whatsapp' ); ?></a>
    <a class="btn btn-wa-ico side-form" href="<?php echo $mail; ?>" aria-label="<?php echo esc_attr( ka_t( 'E-Mail schreiben an' ) ); ?> <?php echo esc_attr( wp_strip_all_tags( ka( 'email' ) ) ); ?>"><?php echo ka_icon( 'mail' ); ?></a>
    <a class="btn btn-wa-ico side-form" href="<?php echo esc_url( ka_url( 'kontakt' ) ); ?>" aria-label="<?php echo esc_attr( ka_t( 'Zum Kontaktformular' ) ); ?>"><?php echo ka_icon( 'document' ); ?></a>
  </div>
</aside>
<a class="wa" id="wa-float" href="<?php echo $sms; ?>" aria-label="<?php echo esc_attr( ka_raw( 'msg_label' ) ); ?>"><?php echo ka_icon( 'whatsapp' ); ?><span class="wa-t"><?php echo ka( 'msg_label' ); ?></span></a>
<?php
}

/** Eine komplette Seite ausgeben. */
function ka_render( $view ) {
	$GLOBALS['ka_view'] = $view;
	get_header();
	ka_chrome();
	$slug = array( 'home' => 'home', 'about' => 'ueber-mich', 'services' => 'leistungen', 'process' => 'ablauf', 'contact' => 'kontakt', 'legal' => 'impressum' );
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
	$view = isset( $GLOBALS['ka_view'] ) ? $GLOBALS['ka_view'] : 'home';
	$next = array(
		'home'     => array( ka_url( 'leistungen' ), ka_raw( 'lei_eyebrow' ) ),
		'services' => array( ka_url( 'ueber-mich' ), ka_raw( 'about_eyebrow' ) ),
		'about'    => array( ka_url( 'ablauf' ), ka_raw( 'abl_eyebrow' ) ),
		'process'  => array( ka_url( 'kontakt' ), ka_raw( 'kon_eyebrow' ) ),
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
  </div>
</section>
<?php
}

/** Teaser-Kacheln der Startseite. */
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
      </figure>
      <div class="h6-copy">
        <p class="hero-greeting h6-lead"><?php echo ka( 'lead_in' ); ?></p>
        <h1 class="hero-brand h6-brand" id="wmslot"><?php echo ka( 'hero_brand' ); ?></h1>
        <p class="h6-tag"><?php echo ka_inline( 'hero_tag' ); ?></p>
        <p class="h6-loc"><?php echo ka( 'hero_loc' ); ?></p>
        <div class="div h6-div" aria-hidden="true"><span class="hgi"></span></div>
        <p class="h6-actions">
          <a class="btn hero-act h6-btn h6-btn-main" href="<?php echo esc_url( ka_url( 'leistungen' ) ); ?>"><?php echo ka_icon( 'sparkle', 'ico fillable h6-spk' ); ?><span><?php echo ka( 'lei_eyebrow' ); ?></span></a>
          <a class="btn hero-act h6-btn h6-btn-line" href="<?php echo esc_url( ka_url( 'kontakt' ) ); ?>"><?php echo ka_icon( 'mail', 'ico fillable' ); ?><span><?php echo ka( 'kon_eyebrow' ); ?></span></a>
        </p>
      </div>
    </div>
  </header>
  </div></div>
</div>

<div class="wrap divwrap h6-after" aria-hidden="true"><div class="div"><span class="hgi"></span></div></div>
<section class="sum-hello" aria-labelledby="hello-h">
  <div class="h7">
    <div class="h7-copy">
      <h2 class="h7-name" id="hello-h"><?php echo preg_replace( '/Manuel/', '<a class="name-link" href="' . esc_url( ka_url( 'ueber-mich' ) ) . '">Manuel</a>', ka( 'hero_name' ), 1 ); ?></h2>
      <p class="h7-sub"><?php echo ka( 'hero_sub' ); ?></p>
      <p class="h7-text"><?php echo ka( 'hero_text' ); ?></p>
      <div class="div h7-div" aria-hidden="true"><span class="hgi"></span></div>
      <div class="h7-phil">
        <h3 class="h7-phil-h"><a class="eyebrow phil-pill" href="<?php echo esc_url( ka_url( 'ueber-mich' ) . '#philosophie' ); ?>"><?php echo rtrim( ka( 'hero_phil_h' ), ':' ); ?></a></h3>
        <ul class="hero-vals h7-vals">
          <?php $vi = array( 'star', 'heart', 'people' ); foreach ( ka_lines( 'hero_vals' ) as $i => $hv ) : ?>
          <li><a class="hv-link" href="<?php echo esc_url( ka_url( 'ueber-mich' ) . '#wert-' . (int) $i ); ?>"><?php echo ka_icon( $vi[ $i % 3 ] ); ?><span><?php echo esc_html( $hv ); ?></span></a></li>
          <?php endforeach; ?>
        </ul>
      </div>
    </div>
    <figure class="h7-portrait">
      <img class="h7-img" src="<?php echo esc_url( get_theme_file_uri( 'assets/portrait-hero.webp' ) ); ?>" width="1136" height="1551" alt="<?php echo esc_attr( ka_raw( 'portrait_alt' ) ); ?>" loading="lazy">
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
      <span class="lei-ico lei-ico-a"><?php echo ka_icon( 'document' ); ?></span>
      <span class="lei-ico lei-ico-b"><?php echo ka_icon( 'bubble' ); ?></span>
      <h3><?php echo esc_html( ka_t( 'Behandlungsübersicht' ) ); ?></h3>
      <p><?php echo ka( 'home_lei_intro' ); ?> <?php echo esc_html( ka_t( 'Bist Du unsicher, was zu Dir passt? Im interaktiven Chat tippst Du ein paar Antworten an und siehst, was für Dich in Frage kommt.' ) ); ?></p>
      <div class="lei-btns">
        <a class="btn lei-btn lei-btn-main" href="<?php echo esc_url( ka_url( 'leistungen' ) ); ?>"><?php echo ka_icon( 'list' ); ?><span><?php echo esc_html( ka_t( 'Zur Liste' ) ); ?></span></a>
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
  $pl = static function ( $t ) { return preg_replace( '/(Würzburg|München|Valencia|Berlin|Kreuzberg Ästhetik)/u', '<i class="pl">$1</i>', str_replace( ' / ', '<br>', esc_html( $t ) ) ); };
  $bg = static function ( $f, $pos, $size = '' ) use ( $tu ) { return 'background-image:url(' . $tu( $f ) . ');background-position:' . $pos . ( $size ? ';background-size:' . $size : '' ); };
  ?>
  <div class="wrap tl-wrap">
    <?php if ( $timg ) : $gal = array(
      array( 'tl-wuerzburg.webp', '50% 55%', 'Würzburg' ),
      array( 'tl-muenchen.webp', '50% 30%', 'München' ),
      array( 'tl-valencia.webp', '50% 50%', 'Valencia' ),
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
      <li class="ka-card <?php echo ( 0 === $i % 2 ) ? 'side-l' : 'side-r'; ?>" tabindex="0" role="button" aria-label="<?php echo esc_attr( ka_t( 'Bild zur Station zeigen' ) ); ?>"><span class="node"><?php echo $node; ?></span><div class="tl-front"><b><?php echo $pl( $e[0] ); ?></b><span><?php echo esc_html( $e[1] ); ?></span><?php if ( $last ) : ?><img class="tl-wm" alt="" src="<?php echo $tu( 'tl-wm.webp' ); ?>"><?php endif; ?><?php echo $turn; ?></div>
        <?php if ( 0 === $i ) : $cl = ka_t( 'Würzburg und München vergleichen' ); ?>
        <div class="tl-back n2"><span class="tl-cmp" style="--x:50%"><span class="tl-img cmp-a" style="<?php echo esc_attr( $bg( 'tl-wuerzburg.webp', '50% 55%' ) ); ?>"><em class="cmp-l">Würzburg</em></span><span class="tl-img cmp-b" style="<?php echo esc_attr( $bg( 'tl-muenchen.webp', '50% 30%' ) ); ?>"><em class="cmp-r">München</em></span><span class="cmp-bar" aria-hidden="true"><i></i></span><input class="cmp-range" type="range" min="0" max="100" value="50" aria-label="<?php echo esc_attr( $cl ); ?>"></span></div>
        <?php elseif ( 1 === $i ) : ?>
        <div class="tl-back n1"><span class="tl-img" style="<?php echo esc_attr( $bg( 'tl-valencia.webp', '50% 50%' ) ); ?>"><em>Valencia</em></span></div>
        <?php elseif ( 2 === $i ) : ?>
        <div class="tl-back n1"><span class="tl-img" style="<?php echo esc_attr( $bg( 'tl-pathologie.jpg', '50% 50%', 'cover' ) ); ?>"><em><?php echo esc_html( ka_t( 'Pathologie' ) ); ?></em></span></div>
        <?php elseif ( 3 === $i ) : ?>
        <div class="tl-back n1"><span class="tl-img" style="<?php echo esc_attr( $bg( 'tl-aesthetik.jpg', '75% 40%', 'cover' ) ); ?>"><em><?php echo esc_html( ka_t( 'Ästhetische Medizin' ) ); ?></em></span></div>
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
    <ol class="steps">
      <?php $si = array( 'bubble', 'talk', 'clipboard', 'document' ); foreach ( $steps as $i => $s ) : ?>
      <li<?php echo 0 === $i ? ' class="step-card"' : ''; ?>><span class="sico"><?php echo ka_icon( $si[ $i % count( $si ) ] ); ?></span><h3><?php $t = trim( preg_replace( '/^.*(?:&|\s[yY]\s)\s*/u', '', str_replace( "\xC2\xAD", '', $s[0] ) ) ); $t = esc_html( mb_strtoupper( mb_substr( $t, 0, 1 ) ) . mb_substr( $t, 1 ) ); echo ( 0 === $i ) ? '<a class="step-link" href="' . esc_url( ka_url( 'kontakt' ) ) . '"><span class="sl-t"><span class="sl-a">' . $t . '</span><span class="sl-k" aria-hidden="true">' . esc_html( ka_t( 'Kontakt' ) ) . '</span></span> <span class="cta-link" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg></span></a>' : $t; ?></h3><p><?php echo esc_html( $s[1] ); ?></p></li>
      <?php endforeach; ?>
    </ol>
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
				if ( $sc > $best ) { $best = $sc; $hit = array( $i ); } elseif ( $sc === $best && $sc > 0 ) { $hit[] = $i; }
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
		else { $t = str_replace( ' / ', ' ', $tl[ $open ][0] ); $out .= '<div class="st-block' . ( $newp ? ' st-newp' : '' ) . '" data-st="' . (int) $open . '"><h4 class="st-h">' . esc_html( $t ) . '</h4><p>' . trim( $buf ) . '</p></div>'; }
		$buf = '';
	};
	foreach ( $groups as $g ) {
		if ( $g[0] !== $open ) { $flush(); $open = $g[0]; $newp = $g[2]; }
		$buf .= $g[1] . ' ';
	}
	$flush();
	/* Der erste Absatz (Haltung der Praxis) rückt ans Ende, auf die Höhe der letzten Station (Kreuzberg Ästhetik) – ohne Rahmen. */
	$t = str_replace( ' / ', ' ', $tl[ $last ][0] );
	$out .= '<div class="st-block st-last" data-st="' . (int) $last . '"><h4 class="st-h">' . esc_html( $t ) . '</h4><p>' . trim( $m[1][0] ) . '</p></div>';
	return $out;
}

function ka_view_about() {
	// Über mich: dasselbe Porträt mit Hemd wie im Startbereich
	$portrait = get_theme_file_uri( 'assets/portrait-hero.webp' );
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
    <div class="pframe"><img class="portrait" src="<?php echo esc_url( $portrait ); ?>" width="900" height="1229" alt="<?php echo esc_attr( ka_raw( 'portrait_alt' ) ); ?>"></div>
    <div>
      <div class="about-head">
        <p class="eyebrow"><?php echo ka( 'about_eyebrow' ); ?></p>
        <h2 class="about-h2"><span><?php echo ka( 'about_h2' ); ?></span></h2>
        <p class="about-sub"><span><?php echo ka( 'hero_sub' ); ?></span></p>
        <div class="div about-div" aria-hidden="true"><span class="hgi"></span></div>
      </div>
      <?php echo ka_story_blocks( preg_replace( '#^\s*<p>\s*Ich lebe und arbeite in Berlin-Kreuzberg\.?\s*</p>#u', '', ka_html( 'about_main' ), 1 ), ka_timeline() ); ?>
      <?php $quals = ka_lines( 'about_quals' ); if ( $quals ) : ?>
      <ul class="quals">
        <?php foreach ( $quals as $q ) : ?><li><?php echo ka_icon( 'shield' ); ?><span><?php echo esc_html( $q ); ?></span></li><?php endforeach; ?>
      </ul>
      <?php endif; ?>
      <?php $pimg = ka_raw( 'about_practice_img' ); if ( '' !== $pimg ) : ?>
      <figure class="practice-img"><img src="<?php echo esc_url( $pimg ); ?>" alt="<?php echo esc_attr( ka_t( 'Praxis Kreuzberg Ästhetik' ) ); ?>" loading="lazy"></figure>
      <?php endif; ?>
      </div>
  </div>
  <div class="wrap about-values">
      <div class="phil-box" id="philosophie">
      <h3 class="about-h"><?php echo ka( 'about_values_h' ); ?></h3>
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
          <p<?php echo 2 === $i ? ' style="position:relative"' : ''; ?>><?php if ( 2 === $i ) : ?><svg class="vrow-wm vrow-wm-flag" style="position:absolute;z-index:-1;left:0;top:0;width:100%;height:100%;opacity:.13;pointer-events:none;-webkit-mask-image:linear-gradient(to bottom,transparent,#000 30%);mask-image:linear-gradient(to bottom,transparent,#000 30%)" viewBox="0 0 36 24" preserveAspectRatio="none" aria-hidden="true"><path fill="#e40303" d="M0 0h36v4H0z"/><path fill="#ff8c00" d="M0 4h36v4H0z"/><path fill="#ffed00" d="M0 8h36v4H0z"/><path fill="#008026" d="M0 12h36v4H0z"/><path fill="#004dff" d="M0 16h36v4H0z"/><path fill="#750787" d="M0 20h36v4H0z"/></svg><?php endif; ?><?php echo ka_mark( esc_html( $v['text'] ) ); ?></p>
          <?php if ( 0 === $i ) : ?><svg class="vrow-wm vrow-wm-steth" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 6h6M38 6h6M17 6v16a12 12 0 0 0 24 0V6M29 34v8a11 11 0 0 0 22 0v-6"/><circle cx="51" cy="31" r="5"/></svg>
          <?php endif; ?>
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
      <h2><?php echo ka( 'lei_h2' ); ?></h2>
      <p><?php echo ka( 'lei_intro' ); ?></p>
    </div>
    <details class="all" open>
      <summary><?php echo ka( 'all_summary' ); ?></summary>
      <div class="search" id="suche">
        <button class="search-toggle" type="button" aria-label="<?php echo esc_attr( ka_t( 'Behandlung suchen' ) ); ?>" aria-expanded="false" aria-controls="preissuche"><?php echo ka_icon( 'search' ); ?></button>
        <label for="preissuche" class="screen-reader-text"><?php echo esc_html( ka_t( 'Behandlung suchen' ) ); ?></label>
        <input id="preissuche" type="search" placeholder="<?php echo esc_attr( ka_t( 'Behandlung suchen, z. B. Peeling oder Filler' ) ); ?>" autocomplete="off">
      </div>
      <p id="nohit" role="status" hidden><?php echo esc_html( ka_t( 'Dazu finde ich nichts in der Liste. Schreibe mir gern, ich helfe Dir weiter.' ) ); ?></p>
      <div class="groups">
      <?php $lon_grp = null; foreach ( ka_groups() as $g ) : if ( $g['deep'] && ! $g['rows'] ) { $lon_grp = $g; continue; } ?>
        <article class="grp<?php echo $g['deep'] ? ' deep glow' : ''; ?><?php echo ( $g['wide'] && ! ka_is_pkg( $g['title'] ) ) ? ' wide' : ''; ?>">
          
          <?php
          $ka_t = mb_strtolower( $g['title'] );
          $ka_ti = 'layers';
          if ( preg_match( '/filler|relleno/u', $ka_t ) ) { $ka_ti = 'face'; }
          elseif ( false !== strpos( $ka_t, 'neuro' ) ) { $ka_ti = 'wave'; }
          elseif ( preg_match( '/haut|skin|piel/u', $ka_t ) ) { $ka_ti = 'leaf'; }
          ?><span class="grp-sym" aria-hidden="true"><?php echo ka_icon( $ka_ti, 'ico' ); ?></span><span class="tag"><?php echo ka_icon( $ka_ti, 'ico tag-ico' ); ?><?php echo esc_html( $g['tag'] ); ?></span>
          <h3><?php echo esc_html( $g['title'] ); ?></h3>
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
            <?php if ( $bl['h'] ) : ?><h4 class="subgrp-h"><?php echo esc_html( $bl['h'] ); ?><?php if ( $hinfo ) : ?><button type="button" class="tinfo-btn" aria-expanded="false" aria-label="<?php echo esc_attr( ka_t( 'Infos zu' ) ); ?> <?php echo esc_attr( $bl['h'] ); ?>">i</button><template class="tinfo-tpl"><?php echo ka_treat_box( $hinfo ); ?></template><?php endif; ?></h4>
            <?php endif; ?>
            <?php if ( ! $bl['h'] && ka_is_pkg( $g['title'] ) ) : ?><p class="pk-note"><?php echo esc_html( ka_t( 'Eine Auswahl:' ) ); ?></p><?php endif; ?>
            <table><tbody>
            <?php foreach ( $bl['rows'] as $r ) : $part = 0 === strpos( $r[0], '+ ' ); if ( $part ) { $r[0] = substr( $r[0], 2 ); } $rinfo = $hinfo ? null : ka_treat_find( $r[0] ); ?>
            <?php $cls = trim( ( $part ? 'row-part ' : '' ) . ( preg_match( '/^(jede\s+weitere|weitere|each\s+additional|additional|more|cada\s+zona\s+adicional|m[aá]s)\b/iu', $r[0] ) ? 'row-sub' : '' ) ); ?><tr<?php echo $cls ? ' class="' . $cls . '"' : ''; ?>><td><?php echo ka_row_label( $r[0], $rinfo ? '<button type="button" class="tinfo-btn" aria-expanded="false" aria-label="' . esc_attr( ka_t( 'Infos zu dieser Behandlung' ) ) . '">i</button><template class="tinfo-tpl">' . ka_treat_box( $rinfo ) . '</template>' : '' ); ?></td><td class="pr<?php echo preg_match( '/\d/', $r[1] ) ? '' : ' pr-note'; ?>"><?php echo esc_html( $r[1] ); ?><?php echo $r[2] ? '<s>' . esc_html( $r[2] ) . '</s>' : ''; ?></td></tr>
            <?php endforeach; ?>
            </tbody></table>
          </div>
          <?php endforeach; ?>
          <?php endif; ?>
        </article>
      <?php endforeach; ?>
      </div>
      <p class="note note-bottom"><?php echo ka( 'lei_note' ); ?></p>
      <?php if ( $lon_grp ) : ?>
      <div class="div lon-div" aria-hidden="true"><span class="hgi"></span></div>
      <div class="lon-box lon-services">
        <span class="lon-wm" aria-hidden="true"><svg class="ico dahlia" viewBox="0 0 200 200" fill="none" stroke="currentColor" stroke-width="1" stroke-linejoin="round" aria-hidden="true"><path d="M134.0 100.0C152.0 117.6 171.2 116.8 194.0 104.5Q197.0 100.0 194.0 95.5C171.2 83.2 152.0 82.4 134.0 100.0ZM129.4 117.0C136.2 141.2 153.3 150.1 179.2 150.9Q184.0 148.5 183.6 143.1C170.1 121.1 153.8 110.8 129.4 117.0ZM117.0 129.4C110.8 153.8 121.1 170.1 143.1 183.6Q148.5 184.0 150.9 179.2C150.1 153.3 141.2 136.2 117.0 129.4ZM100.0 134.0C82.4 152.0 83.2 171.2 95.5 194.0Q100.0 197.0 104.5 194.0C116.8 171.2 117.6 152.0 100.0 134.0ZM83.0 129.4C58.8 136.2 49.9 153.3 49.1 179.2Q51.5 184.0 56.9 183.6C78.9 170.1 89.2 153.8 83.0 129.4ZM70.6 117.0C46.2 110.8 29.9 121.1 16.4 143.1Q16.0 148.5 20.8 150.9C46.7 150.1 63.8 141.2 70.6 117.0ZM66.0 100.0C48.0 82.4 28.8 83.2 6.0 95.5Q3.0 100.0 6.0 104.5C28.8 116.8 48.0 117.6 66.0 100.0ZM70.6 83.0C63.8 58.8 46.7 49.9 20.8 49.1Q16.0 51.5 16.4 56.9C29.9 78.9 46.2 89.2 70.6 83.0ZM83.0 70.6C89.2 46.2 78.9 29.9 56.9 16.4Q51.5 16.0 49.1 20.8C49.9 46.7 58.8 63.8 83.0 70.6ZM100.0 66.0C117.6 48.0 116.8 28.8 104.5 6.0Q100.0 3.0 95.5 6.0C83.2 28.8 82.4 48.0 100.0 66.0ZM117.0 70.6C141.2 63.8 150.1 46.7 150.9 20.8Q148.5 16.0 143.1 16.4C121.1 29.9 110.8 46.2 117.0 70.6ZM129.4 83.0C153.8 89.2 170.1 78.9 183.6 56.9Q184.0 51.5 179.2 49.1C153.3 49.9 136.2 58.8 129.4 83.0ZM125.1 106.7C136.8 125.8 153.6 129.6 176.3 124.5Q180.2 121.5 178.3 116.9C161.3 101.2 144.7 96.0 125.1 106.7ZM118.4 118.4C119.0 140.7 131.7 152.5 153.8 159.3Q158.7 158.7 159.3 153.8C152.5 131.7 140.7 119.0 118.4 118.4ZM106.7 125.1C96.0 144.7 101.2 161.3 116.9 178.3Q121.5 180.2 124.5 176.3C129.6 153.6 125.8 136.8 106.7 125.1ZM93.3 125.1C74.2 136.8 70.4 153.6 75.5 176.3Q78.5 180.2 83.1 178.3C98.8 161.3 104.0 144.7 93.3 125.1ZM81.6 118.4C59.3 119.0 47.5 131.7 40.7 153.8Q41.3 158.7 46.2 159.3C68.3 152.5 81.0 140.7 81.6 118.4ZM74.9 106.7C55.3 96.0 38.7 101.2 21.7 116.9Q19.8 121.5 23.7 124.5C46.4 129.6 63.2 125.8 74.9 106.7ZM74.9 93.3C63.2 74.2 46.4 70.4 23.7 75.5Q19.8 78.5 21.7 83.1C38.7 98.8 55.3 104.0 74.9 93.3ZM81.6 81.6C81.0 59.3 68.3 47.5 46.2 40.7Q41.3 41.3 40.7 46.2C47.5 68.3 59.3 81.0 81.6 81.6ZM93.3 74.9C104.0 55.3 98.8 38.7 83.1 21.7Q78.5 19.8 75.5 23.7C70.4 46.4 74.2 63.2 93.3 74.9ZM106.7 74.9C125.8 63.2 129.6 46.4 124.5 23.7Q121.5 19.8 116.9 21.7C101.2 38.7 96.0 55.3 106.7 74.9ZM118.4 81.6C140.7 81.0 152.5 68.3 159.3 46.2Q158.7 41.3 153.8 40.7C131.7 47.5 119.0 59.3 118.4 81.6ZM125.1 93.3C144.7 104.0 161.3 98.8 178.3 83.1Q180.2 78.5 176.3 75.5C153.6 70.4 136.8 74.2 125.1 93.3ZM119.0 100.0C132.5 113.2 146.9 112.6 164.0 103.4Q167.0 100.0 164.0 96.6C146.9 87.4 132.5 86.8 119.0 100.0ZM116.5 109.5C121.5 127.7 134.3 134.4 153.7 134.9Q158.0 133.5 157.1 129.1C146.9 112.5 134.7 104.8 116.5 109.5ZM109.5 116.5C104.8 134.7 112.5 146.9 129.1 157.1Q133.5 158.0 134.9 153.7C134.4 134.3 127.7 121.5 109.5 116.5ZM100.0 119.0C86.8 132.5 87.4 146.9 96.6 164.0Q100.0 167.0 103.4 164.0C112.6 146.9 113.2 132.5 100.0 119.0ZM90.5 116.5C72.3 121.5 65.6 134.3 65.1 153.7Q66.5 158.0 70.9 157.1C87.5 146.9 95.2 134.7 90.5 116.5ZM83.5 109.5C65.3 104.8 53.1 112.5 42.9 129.1Q42.0 133.5 46.3 134.9C65.7 134.4 78.5 127.7 83.5 109.5ZM81.0 100.0C67.5 86.8 53.1 87.4 36.0 96.6Q33.0 100.0 36.0 103.4C53.1 112.6 67.5 113.2 81.0 100.0ZM83.5 90.5C78.5 72.3 65.7 65.6 46.3 65.1Q42.0 66.5 42.9 70.9C53.1 87.5 65.3 95.2 83.5 90.5ZM90.5 83.5C95.2 65.3 87.5 53.1 70.9 42.9Q66.5 42.0 65.1 46.3C65.6 65.7 72.3 78.5 90.5 83.5ZM100.0 81.0C113.2 67.5 112.6 53.1 103.4 36.0Q100.0 33.0 96.6 36.0C87.4 53.1 86.8 67.5 100.0 81.0ZM109.5 83.5C127.7 78.5 134.4 65.7 134.9 46.3Q133.5 42.0 129.1 42.9C112.5 53.1 104.8 65.3 109.5 83.5ZM116.5 90.5C134.7 95.2 146.9 87.5 157.1 70.9Q158.0 66.5 153.7 65.1C134.3 65.6 121.5 72.3 116.5 90.5ZM111.4 103.7C118.3 117.5 129.4 120.6 144.8 117.5Q148.5 115.8 146.5 112.2C135.9 100.6 125.1 96.6 111.4 103.7ZM107.1 109.7C104.5 124.9 111.7 133.9 125.9 140.5Q130.0 141.3 130.5 137.2C128.7 121.6 122.3 112.0 107.1 109.7ZM100.0 112.0C89.0 122.8 89.5 134.3 97.2 148.0Q100.0 151.0 102.8 148.0C110.5 134.3 111.0 122.8 100.0 112.0ZM92.9 109.7C77.7 112.0 71.3 121.6 69.5 137.2Q70.0 141.3 74.1 140.5C88.3 133.9 95.5 124.9 92.9 109.7ZM88.6 103.7C74.9 96.6 64.1 100.6 53.5 112.2Q51.5 115.8 55.2 117.5C70.6 120.6 81.7 117.5 88.6 103.7ZM88.6 96.3C81.7 82.5 70.6 79.4 55.2 82.5Q51.5 84.2 53.5 87.8C64.1 99.4 74.9 103.4 88.6 96.3ZM92.9 90.3C95.5 75.1 88.3 66.1 74.1 59.5Q70.0 58.7 69.5 62.8C71.3 78.4 77.7 88.0 92.9 90.3ZM100.0 88.0C111.0 77.2 110.5 65.7 102.8 52.0Q100.0 49.0 97.2 52.0C89.5 65.7 89.0 77.2 100.0 88.0ZM107.1 90.3C122.3 88.0 128.7 78.4 130.5 62.8Q130.0 58.7 125.9 59.5C111.7 66.1 104.5 75.1 107.1 90.3ZM111.4 96.3C125.1 103.4 135.9 99.4 146.5 87.8Q148.5 84.2 144.8 82.5C129.4 79.4 118.3 82.5 111.4 96.3ZM106.0 100.0C113.8 108.8 122.1 108.4 132.0 102.2Q135.0 100.0 132.0 97.8C122.1 91.6 113.8 91.2 106.0 100.0ZM104.2 104.2C103.5 116.0 109.7 121.6 121.0 124.2Q124.7 124.7 124.2 121.0C121.6 109.7 116.0 103.5 104.2 104.2ZM100.0 106.0C91.2 113.8 91.6 122.1 97.8 132.0Q100.0 135.0 102.2 132.0C108.4 122.1 108.8 113.8 100.0 106.0ZM95.8 104.2C84.0 103.5 78.4 109.7 75.8 121.0Q75.3 124.7 79.0 124.2C90.3 121.6 96.5 116.0 95.8 104.2ZM94.0 100.0C86.2 91.2 77.9 91.6 68.0 97.8Q65.0 100.0 68.0 102.2C77.9 108.4 86.2 108.8 94.0 100.0ZM95.8 95.8C96.5 84.0 90.3 78.4 79.0 75.8Q75.3 75.3 75.8 79.0C78.4 90.3 84.0 96.5 95.8 95.8ZM100.0 94.0C108.8 86.2 108.4 77.9 102.2 68.0Q100.0 65.0 97.8 68.0C91.6 77.9 91.2 86.2 100.0 94.0ZM104.2 95.8C116.0 96.5 121.6 90.3 124.2 79.0Q124.7 75.3 121.0 75.8C109.7 78.4 103.5 84.0 104.2 95.8ZM101.7 101.0C102.3 109.0 106.6 111.1 113.9 110.0Q117.3 110.0 115.6 107.0C112.9 100.2 108.9 97.5 101.7 101.0ZM100.0 102.0C93.4 106.5 93.7 111.3 98.3 117.0Q100.0 120.0 101.7 117.0C106.3 111.3 106.6 106.5 100.0 102.0ZM98.3 101.0C91.1 97.5 87.1 100.2 84.4 107.0Q82.7 110.0 86.1 110.0C93.4 111.1 97.7 109.0 98.3 101.0ZM98.3 99.0C97.7 91.0 93.4 88.9 86.1 90.0Q82.7 90.0 84.4 93.0C87.1 99.8 91.1 102.5 98.3 99.0ZM100.0 98.0C106.6 93.5 106.3 88.7 101.7 83.0Q100.0 80.0 98.3 83.0C93.7 88.7 93.4 93.5 100.0 98.0ZM101.7 99.0C108.9 102.5 112.9 99.8 115.6 93.0Q117.3 90.0 113.9 90.0C106.6 88.9 102.3 91.0 101.7 99.0Z"/></svg></span>
        <h3 class="lon-h"><?php echo esc_html( $lon_grp['title'] ); ?></h3>
        <?php if ( $lon_grp['desc'] ) : ?><p><?php echo ka_mark( esc_html( implode( ' ', $lon_grp['desc'] ) ) ); ?></p><?php endif; ?>
        <p class="lon-cta"><?php echo ka( 'about_lon_cta' ); ?></p>
      </div>
      <?php endif; ?>
    </details>
    <div class="wrap divwrap" aria-hidden="true"><div class="div"><span class="hgi"></span></div></div>
    <div class="chat-help" id="chat-hilfe">
      <h3 class="chat-h"><?php echo ka( 'chat_h' ); ?></h3>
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

function ka_view_process() {
	?>
<section id="ablauf" class="sub-sec">
  <div class="wrap">
    <div class="intro">
      <p class="eyebrow"><?php echo ka( 'abl_eyebrow' ); ?></p>
      <h2><?php echo ka( 'abl_h2' ); ?></h2>
    </div>
    <ol class="steps">
      <?php $si = array( 'bubble', 'talk', 'clipboard', 'document' ); foreach ( ka_steps() as $i => $s ) : ?>
      <li class="<?php echo ( 1 === $i || 2 === $i ) ? 'same-day-step' : ( 0 === $i ? 'step-card' : '' ); ?>"><span class="sico"><?php echo ka_icon( $si[ $i % count( $si ) ] ); ?></span><h3><?php echo esc_html( $s[0] ); ?></h3><?php if ( 0 === $i ) : ?><a class="step-cta" href="<?php echo esc_url( ka_url( 'kontakt' ) ); ?>"><span class="cta-t"><?php echo esc_html( ka_t( 'Kontakt' ) ); ?></span> <span class="cta-arrow" aria-hidden="true">&rarr;</span></a><?php endif; ?><p><?php echo esc_html( $s[1] ); ?></p><?php if ( 1 === $i ) : ?><button type="button" class="tinfo-btn sd-i" aria-expanded="false" aria-label="<?php echo esc_attr( ka_t( 'Hinweis zu Erstgespräch und Behandlung' ) ); ?>">i</button><template class="tinfo-tpl"><div class="tinfo-in"><p class="tinfo-what"><?php echo ka( 'abl_same_day' ); ?></p></div></template><?php endif; ?></li>
      <?php endforeach; ?>
    </ol>
    <div class="div step-check-div" aria-hidden="true"><span class="hgi"></span></div>
    <?php $cka = isset( $_GET['ka'] ) ? sanitize_key( wp_unslash( $_GET['ka'] ) ) : ''; $cl_items = ka_lines( 'check_items' ); ?>
    <div class="check" id="checkliste">
      <svg class="ka-clip" viewBox="0 0 200 260" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="22" y="26" width="156" height="222" rx="14"/><rect x="38" y="46" width="124" height="188" rx="4"/><path d="M74 26v-6a8 8 0 0 1 8-8h36a8 8 0 0 1 8 8v6"/><rect x="66" y="22" width="68" height="26" rx="7"/><circle cx="100" cy="17" r="3.4"/><path d="M54 80l7 7 12-14M84 80h60M54 114l7 7 12-14M84 114h52M54 148l7 7 12-14M84 148h58M58 182h11M84 182h40"/><path d="M148 214l38-62 10 6-38 62-13 7z"/><path d="M182 158l10 6M145 226l3-12"/></svg>
      <h3><?php echo ka( 'check_h3' ); ?></h3>
      <p><?php echo ka( 'check_intro' ); ?></p>
      <ul>
        <?php foreach ( $cl_items as $i => $c ) : ?>
        <li><label for="c<?php echo (int) $i + 1; ?>"><input id="c<?php echo (int) $i + 1; ?>" type="checkbox"><span><?php echo esc_html( $c ); ?></span></label></li>
        <?php endforeach; ?>
      </ul>
      <div class="ck-acts">
        <a class="btn ck-btn ck-dl" download href="<?php echo esc_url( get_theme_file_uri( 'assets/erstgespraech-checkliste.pdf' ) ); ?>"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg><?php echo esc_html( ka_t( 'Liste als PDF' ) ); ?></a>
        <button type="button" class="btn ck-btn ck-send-open" aria-expanded="<?php echo $cka && 0 === strpos( $cka, 'cl' ) ? 'true' : 'false'; ?>"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12l16-8-6 16-3-7z"/></svg><?php echo esc_html( ka_t( 'Online ausfüllen und senden' ) ); ?></button>
      </div>
      <p class="ck-hint"><?php echo esc_html( ka_t( 'Das PDF kannst Du am Computer ausfüllen oder ausdrucken und von Hand ausfüllen.' ) ); ?></p>
      <p id="ck-note" class="ck-ok<?php echo 'clsent' === $cka ? '' : ' ck-err'; ?>" role="status" tabindex="-1"<?php echo 0 === strpos( $cka, 'cl' ) ? '' : ' hidden'; ?>><?php echo 'clsent' === $cka ? esc_html( ka_t( 'Danke, Deine Liste ist bei mir angekommen. Ich melde mich bei Dir.' ) ) : ( 0 === strpos( $cka, 'cl' ) ? esc_html( ka_t( 'Das Senden hat leider nicht geklappt. Bitte versuche es noch einmal oder schreibe mir direkt.' ) ) : '' ); ?></p>
      <form class="ck-form" method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>"<?php echo $cka && 0 === strpos( $cka, 'cl' ) && 'clsent' !== $cka ? '' : ' hidden'; ?>>
        <input type="hidden" name="action" value="ka_checklist">
        <input type="hidden" name="ka_lang" value="<?php echo esc_attr( ka_lang() ); ?>">
        <input type="hidden" name="ka_back" value="<?php echo esc_url( ka_url( 'ablauf' ) ); ?>">
        <?php wp_nonce_field( 'ka_checklist', 'ka_nonce' ); ?>
        <div class="hp" aria-hidden="true"><label><?php echo esc_html( ka_t( 'Bitte leer lassen' ) ); ?><input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
        <div class="ckf-two">
          <label class="ckf-row"><span><?php echo esc_html( ka_t( 'Name' ) ); ?></span><input type="text" name="name" autocomplete="name" required></label>
          <label class="ckf-row"><span><?php echo esc_html( ka_t( 'E-Mail' ) ); ?></span><input type="email" name="email" autocomplete="email" required></label>
        </div>
        <?php foreach ( $cl_items as $i => $c ) : ?>
        <label class="ckf-row"><span><?php echo esc_html( $c ); ?></span><textarea rows="2" name="f<?php echo (int) $i; ?>"></textarea></label>
        <?php endforeach; ?>
        <label class="ckf-consent"><input type="checkbox" name="consent" value="1" required><span><?php echo ka( 'kon_consent' ); ?></span></label>
        <button class="btn deep" type="submit"><?php echo esc_html( ka_t( 'Liste senden' ) ); ?></button>
        <p class="form-srv"><?php echo esc_html( ka_t( 'Deine Angaben werden direkt über meinen eigenen Server übermittelt.' ) ); ?></p>
      </form>
    </div>
  </div>
</section>

<div class="wrap divwrap" aria-hidden="true"><div class="div"><span class="hgi"></span></div></div>
<?php
	ka_view_faq();
	ka_atlas();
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
      <?php foreach ( ka_faq() as $i => $qa ) : ?>
      <details name="ka-faq"<?php echo 0 === $i ? ' open' : ''; ?>><summary><span class="faq-ico" aria-hidden="true"><?php echo ka_icon( array( 'question', 'shield', 'clipboard', 'heart', 'bubble', 'leaf' )[ $i % 6 ], 'ico' ); ?></span><span class="faq-q"><?php echo esc_html( $qa[0] ); ?></span></summary><p><?php echo ka_mark( esc_html( $qa[1] ) ); ?></p></details>
      <?php endforeach; ?>
    </div>
  </div>
</section>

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
      <h2><?php echo ka( 'kon_h2' ); ?></h2>
      <p><?php echo ka( 'kon_text' ); ?></p>
      <p class="sum-contact kon-page-btns">
        <a class="btn hero-main" href="<?php echo esc_attr( ka_mail_href() ); ?>"><?php echo ka_icon( 'mail', 'ico fillable' ); ?><span><?php echo esc_html( ka_t( 'E-Mail' ) ); ?></span></a>
        <a class="btn hero-main kon-wa" href="<?php echo $sms; ?>"><?php echo ka_icon( 'whatsapp', 'ico fillable' ); ?><span>WhatsApp</span></a>
      </p>
    </div>
    <div class="div contact-div" aria-hidden="true"><span class="hgi"></span></div>
    <form id="contact-form" method="post" action="<?php echo esc_url( admin_url( 'admin-post.php' ) ); ?>">
      <input type="hidden" name="action" value="ka_contact">
      <input type="hidden" name="ka_lang" value="<?php echo esc_attr( ka_lang() ); ?>">
      <input type="hidden" name="ka_back" value="<?php echo esc_url( ka_url( 'kontakt' ) ); ?>">
      <?php wp_nonce_field( 'ka_contact', 'ka_nonce' ); ?>
      <p id="note" class="form-note<?php echo 'sent' === $ka ? ' ok' : ( $ka ? ' err' : '' ); ?>" role="status" tabindex="-1"<?php echo $ka ? '' : ' hidden'; ?>><?php echo 'sent' === $ka ? ka( 'kon_ok' ) : ( $ka ? ka( 'kon_err' ) : '' ); ?></p>
      <div class="hp" aria-hidden="true"><label><?php echo esc_html( ka_t( 'Bitte leer lassen' ) ); ?><input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>
      <label for="vorname"><?php echo esc_html( ka_t( 'Vorname' ) ); ?><input id="vorname" name="vorname" autocomplete="given-name" required></label>
      <label for="nachname"><?php echo esc_html( ka_t( 'Nachname' ) ); ?><input id="nachname" name="nachname" autocomplete="family-name" required></label>
      <label class="full" for="email"><?php echo esc_html( ka_t( 'E-Mail' ) ); ?><input id="email" name="email" type="email" autocomplete="email" required></label>
      <label class="full" for="nachricht"><?php echo esc_html( ka_t( 'Deine Nachricht' ) ); ?><textarea id="nachricht" name="nachricht" required></textarea></label>
      <label class="full consent" for="consent"><input id="consent" name="consent" value="1" type="checkbox" required><span><?php echo ka( 'kon_consent' ); ?></span></label>
      <div class="full"><button class="btn deep" type="submit"><?php echo ka( 'kon_send' ); ?></button></div>
      <p class="full form-srv"><?php echo esc_html( ka_t( 'Deine Angaben werden direkt über meinen eigenen Server übermittelt.' ) ); ?></p>
    </form>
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
