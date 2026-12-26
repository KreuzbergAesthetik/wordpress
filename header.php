<!doctype html>
<html <?php language_attributes(); ?> data-theme="light">
<head>
<meta charset="<?php bloginfo( 'charset' ); ?>">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<script>try{if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion:reduce)').matches)document.documentElement.classList.add('calm')}catch(e){}</script>
<script>try{if(sessionStorage.getItem('ka_seen'))document.documentElement.classList.add('seen');if(localStorage.getItem('ka_calm')==='1')document.documentElement.classList.add('calm')}catch(e){}</script>
<script>try{if(sessionStorage.getItem('ka_pgt')){document.documentElement.classList.add('pgt-on');setTimeout(function(){document.documentElement.classList.remove('pgt-on')},3000)}}catch(e){}</script>
<script>
(function(){var p='auto';try{p=localStorage.getItem('ka-appearance')||'auto'}catch(e){}
if(p!=='light'&&p!=='dark')p='auto';
var dark=p==='dark'||(p==='auto'&&window.matchMedia&&window.matchMedia('(prefers-color-scheme:dark)').matches);
document.documentElement.setAttribute('data-theme',dark?'dark':'light');
document.documentElement.setAttribute('data-appearance',p);
})();
</script>
<?php foreach ( array( 'linie', 'flaeche', 'sand' ) as $ka_hg ) : ?><link rel="preload" as="image" type="image/png" crossorigin href="<?php echo esc_url( get_theme_file_uri( 'assets/sanduhr-' . $ka_hg . '.png' ) ); ?>"><?php endforeach; ?>

<?php wp_head(); ?>
</head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
