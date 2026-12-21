<?php
/**
 * Mehrsprachigkeit: Deutsch (Standard), Englisch unter /en/, Spanisch unter /es/.
 * Die Übersetzungen liegen in inc/lang/en.json und inc/lang/es.json.
 * Texte, die im Menü „Inhalte“ geändert werden, gelten nur für die deutsche Seite.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

/** Verfügbare Sprachen: Kürzel => Name */
function ka_langs() { return array( 'de' => 'Deutsch', 'en' => 'English', 'es' => 'Español' ); }

/** Aktuelle Sprache (de, en oder es). */
function ka_lang() {
	if ( isset( $GLOBALS['ka_lang'] ) ) { return $GLOBALS['ka_lang']; }
	$l = function_exists( 'get_query_var' ) ? get_query_var( 'ka_lang' ) : '';
	return ( 'en' === $l || 'es' === $l ) ? $l : 'de';
}

/** Übersetzungstabelle der aktuellen Sprache (Felder und Beschriftungen). */
function ka_lang_data( $lang = null ) {
	static $cache = array();
	$lang = $lang ? $lang : ka_lang();
	if ( 'de' === $lang ) { return array( 'fields' => array(), 'ui' => array() ); }
	if ( ! isset( $cache[ $lang ] ) ) {
		$f = get_theme_file_path( 'inc/lang/' . $lang . '.json' );
		$d = file_exists( $f ) ? json_decode( (string) file_get_contents( $f ), true ) : null;
		$cache[ $lang ] = is_array( $d ) ? $d + array( 'fields' => array(), 'ui' => array() ) : array( 'fields' => array(), 'ui' => array() );
	}
	return $cache[ $lang ];
}

/** Übersetzung eines Felds der „Inhalte“, oder null (dann gilt Deutsch). */
function ka_lang_field( $key ) {
	if ( 'de' === ka_lang() ) { return null; }
	$d = ka_lang_data();
	return isset( $d['fields'][ $key ] ) ? $d['fields'][ $key ] : null;
}

/** Feste Beschriftung übersetzen (Schlüssel ist der deutsche Text). */
function ka_t( $de ) {
	if ( 'de' === ka_lang() ) { return $de; }
	$d = ka_lang_data();
	return isset( $d['ui'][ $de ] ) ? $d['ui'][ $de ] : $de;
}

/** Sprach-Präfix der Adressen ('' für Deutsch, 'en/' oder 'es/'). */
function ka_lang_prefix( $lang = null ) {
	$lang = $lang ? $lang : ka_lang();
	return 'de' === $lang ? '' : $lang . '/';
}

/** Startseite in der aktuellen (oder angegebenen) Sprache. */
function ka_home( $lang = null ) { return home_url( '/' . ka_lang_prefix( $lang ) ); }

/** Seitenadresse eines Slugs in einer anderen Sprache (für die Sprachauswahl und hreflang). */
function ka_url_in( $lang, $slug = '' ) {
	return '' === $slug ? ka_home( $lang ) : home_url( '/' . ka_lang_prefix( $lang ) . $slug . '/' );
}

/** Slug der aktuell angezeigten Seite ('' = Startseite). */
function ka_current_slug() {
	$map = array( 'about' => 'ueber-mich', 'services' => 'leistungen', 'process' => 'ablauf', 'info' => 'info', 'contact' => 'kontakt' );
	$v   = isset( $GLOBALS['ka_view'] ) ? $GLOBALS['ka_view'] : 'home';
	return isset( $map[ $v ] ) ? $map[ $v ] : '';
}

/* ---------- Adressen /en/ und /es/ ---------- */
add_filter( 'query_vars', function ( $v ) { $v[] = 'ka_lang'; return $v; } );

add_action( 'init', function () {
	add_rewrite_rule( '^(en|es)/?$', 'index.php?ka_lang=$matches[1]', 'top' );
	add_rewrite_rule( '^(en|es)/(ueber-mich|leistungen|ablauf|info|kontakt)/?$', 'index.php?pagename=$matches[2]&ka_lang=$matches[1]', 'top' );
	// Regeln einmalig neu schreiben, wenn sich die Sprach-Regeln ändern.
	if ( get_option( 'ka_i18n_rules' ) !== '2' ) {
		flush_rewrite_rules( false );
		update_option( 'ka_i18n_rules', '2' );
	}
} );

/* /en/ und /es/ zeigen die Startseite; keine Weiterleitung auf die deutsche Adresse. */
add_filter( 'template_include', function ( $t ) {
	if ( 'de' !== ka_lang() && ! get_query_var( 'pagename' ) ) {
		return get_theme_file_path( 'front-page.php' );
	}
	return $t;
} );
add_filter( 'redirect_canonical', function ( $r ) { return 'de' !== ka_lang() ? false : $r; } );
add_action( 'wp', function () {
	if ( 'de' !== ka_lang() ) {
		global $wp_query;
		$wp_query->is_404 = false;
		status_header( 200 );
	}
} );

/* Sprache im <html lang> */
add_filter( 'language_attributes', function ( $out ) {
	$l = ka_lang();
	if ( 'de' === $l ) { return $out; }
	return preg_replace( '/lang="[^"]*"/', 'lang="' . $l . '"', $out );
} );

/* Titel der Startseite (alle Sprachen) */
add_filter( 'pre_get_document_title', function ( $t ) {
	if ( get_query_var( 'pagename' ) || ! ( is_front_page() || is_home() ) ) { return $t; }
	$titles = array(
		'de' => 'Kreuzberg Ästhetik – Faltenbehandlung & Ästhetische Medizin in Berlin',
		'en' => 'Kreuzberg Ästhetik – Wrinkle Treatment & Aesthetic Medicine in Berlin',
		'es' => 'Kreuzberg Ästhetik – Tratamiento de arrugas y medicina estética en Berlín',
	);
	$l = ka_lang();
	return isset( $titles[ $l ] ) ? $titles[ $l ] : $titles['de'];
}, 20 );

/* Seitentitel übersetzen */
add_filter( 'document_title_parts', function ( $p ) {
	if ( 'de' === ka_lang() ) { return $p; }
	$titles = array( 'ueber-mich' => 'Über mich', 'leistungen' => 'Behandlungen', 'ablauf' => 'Ablauf und FAQ', 'info' => 'Info', 'kontakt' => 'Kontakt' );
	$s = get_query_var( 'pagename' );
	if ( $s && isset( $titles[ $s ] ) ) { $p['title'] = ka_t( $titles[ $s ] ); }
	elseif ( ! $s ) { $p['title'] = ka_raw( 'brand' ); unset( $p['tagline'] ); }
	return $p;
} );

/* Suchmaschinen: Hinweis auf die anderen Sprachfassungen */
add_action( 'wp_head', function () {
	if ( ! is_front_page() && ! get_query_var( 'pagename' ) && 'de' === ka_lang() ) { return; }
	$s = get_query_var( 'pagename' );
	if ( $s && ! in_array( $s, array( 'ueber-mich', 'leistungen', 'ablauf', 'info', 'kontakt' ), true ) ) { return; }
	foreach ( array_keys( ka_langs() ) as $l ) {
		echo '<link rel="alternate" hreflang="' . esc_attr( $l ) . '" href="' . esc_url( ka_url_in( $l, $s ? $s : '' ) ) . '">' . "\n";
	}
	echo '<link rel="alternate" hreflang="x-default" href="' . esc_url( ka_url_in( 'de', $s ? $s : '' ) ) . '">' . "\n";
}, 2 );
