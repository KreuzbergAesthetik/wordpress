<?php
/**
 * Kreuzberg Ästhetik: Theme-Funktionen
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

/* true = Entwurfsmodus: zeigt oben einen Hinweis und markiert offene [Stellen]. false = Live. */
if ( ! defined( 'KA_DRAFT' ) ) { define( 'KA_DRAFT', false ); }
// Impressum und Datenschutz aus dem Theme (inc/legal/) statt aus dem Seiteninhalt; false = Seiteninhalt hat Vorrang.
if ( ! defined( 'KA_LEGAL_BUNDLED' ) ) { define( 'KA_LEGAL_BUNDLED', true ); }
/* Empfänger der Kontaktformular-Nachrichten */
if ( ! defined( 'KA_MAIL_TO' ) ) { define( 'KA_MAIL_TO', 'info@kreuzberg-aesthetik.de' ); }

require_once get_theme_file_path( 'inc/i18n.php' );
require_once get_theme_file_path( 'inc/icons.php' );
require_once get_theme_file_path( 'inc/content.php' );
require_once get_theme_file_path( 'inc/atlas.php' );
require_once get_theme_file_path( 'inc/views.php' );
require_once get_theme_file_path( 'inc/admin.php' );

add_filter( 'body_class', function ( $c ) {
	$c[] = ( is_front_page() || ( 'de' !== ka_lang() && ! get_query_var( 'pagename' ) ) ) ? 'home-page' : 'sub';
	$c[] = 'lang-' . ka_lang();
	return $c;
} );

add_action( 'after_setup_theme', function () {
	add_theme_support( 'title-tag' );
	add_theme_support( 'html5', array( 'style', 'script' ) );
} );

add_action( 'wp_enqueue_scripts', function () {
	// Versionsnummer + Änderungszeit der Datei: Browser und Caches laden nach jedem Theme-Update garantiert die neuen Dateien.
	$v  = wp_get_theme()->get( 'Version' );
	$vf = function ( $f ) use ( $v ) { $p = get_theme_file_path( $f ); return $v . '.' . ( file_exists( $p ) ? filemtime( $p ) : '0' ); };
	wp_enqueue_style( 'ka-style', get_stylesheet_uri(), array(), $vf( 'style.css' ) );
	// Reduzierte Gestaltung (ab 279): liegt über style.css, erzeugt von uebergabe/hybrid_bauen.py
	wp_enqueue_style( 'ka-hybrid', get_theme_file_uri( 'hybrid.css' ), array( 'ka-style' ), $vf( 'hybrid.css' ) );
	wp_enqueue_script( 'ka-day-cycle', get_theme_file_uri( 'day-cycle.js' ), array(), $vf( 'day-cycle.js' ), array( 'in_footer' => true, 'strategy' => 'defer' ) );
	{
		wp_enqueue_script( 'ka-script', get_theme_file_uri( 'script.js' ), array(), $vf( 'script.js' ), array( 'in_footer' => true, 'strategy' => 'defer' ) );
		wp_enqueue_script( 'ka-hybrid', get_theme_file_uri( 'hybrid.js' ), array( 'ka-script' ), $vf( 'hybrid.js' ), array( 'in_footer' => true, 'strategy' => 'defer' ) );
		wp_add_inline_script( 'ka-script', 'window.KA_DATA=' . wp_json_encode( ka_js_data(), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) . ';', 'before' );
	}
	// Muskelatlas: Seite Ablauf und FAQ (de, en, es). Texte für en/es kommen aus inc/lang/atlas-*.json.
	if ( in_array( get_query_var( 'pagename' ), array( 'info', 'ablauf' ), true ) ) {
		wp_enqueue_style( 'ka-atlas', get_theme_file_uri( 'assets/muskelatlas.css' ), array( 'ka-hybrid' ), $vf( 'assets/muskelatlas.css' ) );
		wp_enqueue_script( 'ka-atlas', get_theme_file_uri( 'assets/muskelatlas.js' ), array(), $vf( 'assets/muskelatlas.js' ), array( 'in_footer' => true, 'strategy' => 'defer' ) );
		$ka_atlas_t = ka_atlas_dict();
		if ( $ka_atlas_t ) {
			wp_add_inline_script( 'ka-atlas', 'window.KA_ATLAS_T=' . wp_json_encode( $ka_atlas_t, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) . ';', 'before' );
		}
	}
	// Standard-Block-Styles werden nicht gebraucht.
	wp_dequeue_style( 'wp-block-library' );
	wp_dequeue_style( 'wp-block-library-theme' );
	wp_dequeue_style( 'global-styles' );
	wp_dequeue_style( 'classic-theme-styles' );
}, 20 );

/* Keine externen Emoji-Skripte */
remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
remove_action( 'wp_print_styles', 'print_emoji_styles' );

/* Beschreibung und strukturierte Daten für Suchmaschinen */
/* Symbol für den Startbildschirm (Handy: „Zum Startbildschirm hinzufügen“ bzw. „Installieren“): Logo mit „www.“ als Apple-Symbol und über ein Web-App-Manifest (Android/Chrome). Das Manifest kommt von der Startadresse der Website, damit sein Gültigkeitsbereich die ganze Seite umfasst. Das Symbol im Browser-Tab bleibt unverändert. */
add_action( 'template_redirect', function () {
	if ( ! isset( $_GET['ka-manifest'] ) ) { return; }
	$u = get_theme_file_uri( 'assets/' );
	nocache_headers();
	header( 'Content-Type: application/manifest+json; charset=utf-8' );
	echo wp_json_encode( array(
		'id'               => home_url( '/' ),
		'name'             => 'Kreuzberg Ästhetik',
		'short_name'       => 'Kreuzberg Ästhetik',
		'start_url'        => home_url( '/' ),
		'scope'            => home_url( '/' ),
		'display'          => 'standalone',
		'background_color' => '#ffffff',
		'theme_color'      => '#012265',
		'lang'             => 'de',
		'icons'            => array(
			array( 'src' => $u . 'app-icon-192.png', 'sizes' => '192x192', 'type' => 'image/png', 'purpose' => 'any' ),
			array( 'src' => $u . 'app-icon-512.png', 'sizes' => '512x512', 'type' => 'image/png', 'purpose' => 'any' ),
		),
	), JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES );
	exit;
}, 0 );
/* Eigenes Logo als Website-Symbol: ersetzt das WordPress-Standardsymbol (Tab, Google, Lesezeichen, Startbildschirm). */
remove_action( 'wp_head', 'wp_site_icon', 99 );
add_filter( 'get_site_icon_url', function () { return get_theme_file_uri( 'assets/favicon-192.png' ); } );
add_action( 'wp_head', function () {
	$u = get_theme_file_uri( 'assets/' );
	echo '<link rel="icon" href="' . esc_url( $u . 'favicon.ico' ) . '" sizes="any">' . "\n";
	echo '<link rel="icon" type="image/png" sizes="32x32" href="' . esc_url( $u . 'favicon-32.png' ) . '">' . "\n";
	echo '<link rel="icon" type="image/png" sizes="48x48" href="' . esc_url( $u . 'favicon-48.png' ) . '">' . "\n";
	echo '<link rel="icon" type="image/png" sizes="192x192" href="' . esc_url( $u . 'favicon-192.png' ) . '">' . "\n";
	echo '<link rel="apple-touch-icon" sizes="180x180" href="' . esc_url( $u . 'app-icon-180.png' ) . '">' . "\n";
	echo '<link rel="manifest" href="' . esc_url( home_url( '/?ka-manifest=1' ) ) . '">' . "\n";
	echo '<meta name="theme-color" content="#012265">' . "\n";
}, 1 );

add_action( 'wp_head', function () {
	if ( ! is_front_page() && ! ( 'de' !== ka_lang() && ! get_query_var( 'pagename' ) ) ) { return; }
	$desc = wp_strip_all_tags( ka_raw( 'hero_h1' ) ) . '. ' . ka_raw( 'hero_text' );
	echo '<meta name="description" content="' . esc_attr( $desc ) . '">' . "\n";
	$ld = array(
		'@context'  => 'https://schema.org',
		'@type'     => 'MedicalBusiness',
		'name'      => ka_raw( 'brand' ),
		'url'       => ka_home(),
		'telephone' => ka_digits( ka_raw( 'phone_link' ) ),
		'email'     => ka_raw( 'email' ),
		'description' => $desc,
		'address'   => array( '@type' => 'PostalAddress', 'addressLocality' => 'Berlin', 'addressCountry' => 'DE' ),
	);
	echo '<script type="application/ld+json">' . wp_json_encode( $ld, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) . '</script>' . "\n";
}, 5 );

/* Kontaktformular */
function ka_contact_handler() {
	$back = home_url( '/' );
	if ( ! empty( $_POST['ka_back'] ) ) {
		$back = wp_validate_redirect( esc_url_raw( wp_unslash( $_POST['ka_back'] ) ), $back );
	}
	$fail = function () use ( $back ) {
		wp_safe_redirect( add_query_arg( 'ka', 'error', $back ) . '#kontakt' );
		exit;
	};
	if ( ! isset( $_POST['ka_nonce'] ) || ! wp_verify_nonce( sanitize_text_field( wp_unslash( $_POST['ka_nonce'] ) ), 'ka_contact' ) ) {
		$fail();
	}
	// Honeypot: Bots füllen das Feld aus.
	if ( ! empty( $_POST['website'] ) ) {
		wp_safe_redirect( add_query_arg( 'ka', 'sent', $back ) . '#kontakt' );
		exit;
	}
	// Mindestzeit: Das Formular wird erst nach ein paar Sekunden akzeptiert (Zeitstempel ist serverseitig signiert).
	$ts = isset( $_POST['ka_ts'] ) ? sanitize_text_field( wp_unslash( $_POST['ka_ts'] ) ) : '';
	$parts = explode( '.', $ts );
	if ( 2 !== count( $parts ) || ! hash_equals( wp_hash( 'ka_ts|' . $parts[0] ), $parts[1] ) ) { $fail(); }
	$age = time() - (int) $parts[0];
	if ( $age < 4 || $age > 3 * DAY_IN_SECONDS ) { $fail(); }
	// Mengenbegrenzung: höchstens 3 Anfragen pro Stunde und Absender.
	$ip   = isset( $_SERVER['REMOTE_ADDR'] ) ? (string) $_SERVER['REMOTE_ADDR'] : '';
	$rkey = 'ka_rl_' . md5( $ip . wp_salt() );
	$cnt  = (int) get_transient( $rkey );
	if ( $cnt >= 3 ) { $fail(); }
	$first = isset( $_POST['vorname'] ) ? sanitize_text_field( wp_unslash( $_POST['vorname'] ) ) : '';
	$last  = isset( $_POST['nachname'] ) ? sanitize_text_field( wp_unslash( $_POST['nachname'] ) ) : '';
	$email = isset( $_POST['email'] ) ? sanitize_email( wp_unslash( $_POST['email'] ) ) : '';
	$msg   = isset( $_POST['nachricht'] ) ? sanitize_textarea_field( wp_unslash( $_POST['nachricht'] ) ) : '';
	if ( '' === $first || '' === $last || ! is_email( $email ) || '' === $msg || empty( $_POST['consent'] ) ) {
		$fail();
	}
	set_transient( $rkey, $cnt + 1, HOUR_IN_SECONDS );
	$lang  = isset( $_POST['ka_lang'] ) && in_array( $_POST['ka_lang'], array( 'en', 'es' ), true ) ? sanitize_key( wp_unslash( $_POST['ka_lang'] ) ) : 'de';
	// Bestätigung per E-Mail: Die Anfrage wird erst weitergeleitet, wenn die Person den Link in der Bestätigungsmail anklickt.
	$token = wp_generate_password( 32, false, false );
	set_transient( 'ka_pend_' . $token, array( 'first' => $first, 'last' => $last, 'email' => $email, 'msg' => $msg, 'lang' => $lang, 'back' => $back ), 2 * DAY_IN_SECONDS );
	$link = add_query_arg( array( 'action' => 'ka_confirm', 't' => $token ), admin_url( 'admin-post.php' ) );
	$brand = wp_specialchars_decode( ka_raw( 'brand' ), ENT_QUOTES );
	if ( 'en' === $lang ) {
		$sub = 'Please confirm your request – ' . $brand;
		$txt = "Hello $first,\n\nplease confirm your request by clicking this link (valid for 48 hours):\n\n$link\n\nIf you did not send a request, simply ignore this email.\n\n$brand";
	} elseif ( 'es' === $lang ) {
		$sub = 'Confirma tu solicitud – ' . $brand;
		$txt = "Hola $first,\n\nconfirma tu solicitud con este enlace (válido durante 48 horas):\n\n$link\n\nSi no has enviado ninguna solicitud, ignora este correo.\n\n$brand";
	} else {
		$sub = 'Bitte bestätige Deine Anfrage – ' . $brand;
		$txt = "Hallo $first,\n\nbitte bestätige Deine Anfrage mit einem Klick auf diesen Link (48 Stunden gültig):\n\n$link\n\nWenn Du keine Anfrage gesendet hast, ignoriere diese E-Mail einfach.\n\n$brand";
	}
	$ok = wp_mail( $email, $sub, $txt, array( 'Content-Type: text/plain; charset=UTF-8' ) );
	wp_safe_redirect( add_query_arg( 'ka', $ok ? 'check' : 'error', $back ) . '#kontakt' );
	exit;
}
add_action( 'admin_post_nopriv_ka_contact', 'ka_contact_handler' );
add_action( 'admin_post_ka_contact', 'ka_contact_handler' );

/* Klick auf den Bestätigungslink: erst jetzt geht die Anfrage an die Praxis. */
function ka_confirm_handler() {
	$token = isset( $_GET['t'] ) ? preg_replace( '/[^A-Za-z0-9]/', '', wp_unslash( $_GET['t'] ) ) : '';
	$d     = '' !== $token ? get_transient( 'ka_pend_' . $token ) : false;
	if ( ! is_array( $d ) ) {
		wp_safe_redirect( add_query_arg( 'ka', 'error', home_url( '/' ) ) . '#kontakt' );
		exit;
	}
	delete_transient( 'ka_pend_' . $token );
	$lang    = $d['lang'];
	$subject = 'Terminanfrage über die Website' . ( 'de' !== $lang ? ' (' . strtoupper( $lang ) . ')' : '' );
	$body    = "Name: {$d['first']} {$d['last']}\nE-Mail: {$d['email']} (per Bestätigungslink verifiziert)\n\n{$d['msg']}\n\nDie Person hat der Verarbeitung ihrer Angaben zur Beantwortung der Anfrage zugestimmt.";
	$headers = array( 'Content-Type: text/plain; charset=UTF-8', 'Reply-To: ' . $d['first'] . ' ' . $d['last'] . ' <' . $d['email'] . '>' );
	$ok = wp_mail( ka_raw( 'email' ), $subject, $body, $headers );
	wp_safe_redirect( add_query_arg( 'ka', $ok ? 'sent' : 'error', $d['back'] ) . '#kontakt' );
	exit;
}
add_action( 'admin_post_nopriv_ka_confirm', 'ka_confirm_handler' );
add_action( 'admin_post_ka_confirm', 'ka_confirm_handler' );



/* Theme-Version sichtbar machen: oben in der schwarzen Admin-Leiste (nur für angemeldete Admins) und als Kommentar im Seitenquelltext. */
add_action( 'admin_bar_menu', function ( $bar ) {
	if ( ! current_user_can( 'edit_theme_options' ) ) { return; }
	$bar->add_node( array( 'id' => 'ka-version', 'title' => 'Theme ' . esc_html( wp_get_theme()->get( 'Version' ) ), 'href' => admin_url( 'themes.php' ) ) );
}, 100 );
add_action( 'wp_footer', function () {
	echo "\n<!-- Kreuzberg Ästhetik Theme " . esc_html( wp_get_theme()->get( 'Version' ) ) . " -->\n";
}, 99 );

/* Seite „Info“ (Muskelatlas) einmalig anlegen, falls es sie noch nicht gibt. */
add_action( 'init', function () {
	if ( get_option( 'ka_info_page' ) === '1' || ! function_exists( 'wp_insert_post' ) ) { return; }
	if ( ! get_page_by_path( 'info' ) ) {
		wp_insert_post( array( 'post_type' => 'page', 'post_status' => 'publish', 'post_title' => 'Info', 'post_name' => 'info' ) );
	}
	update_option( 'ka_info_page', '1' );
	flush_rewrite_rules( false );
}, 30 );
