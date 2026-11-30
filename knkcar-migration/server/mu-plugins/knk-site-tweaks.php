<?php
/**
 * Plugin Name: K&K site tweaks
 * Description: Organization schema address/contact, robots.txt Content-Signal, Markdown versions of pages for AI agents (Accept: text/markdown) and WebMCP labels on the contact forms. Source: knkcar-migration kit (GitHub ayberik/qwe).
 * Version: 1.1.0
 */
if ( ! defined( 'ABSPATH' ) ) exit;

/* 1. Organization schema: postal address + customer-service contact (no phone, by owner's choice). */
add_filter( 'aioseo_schema_output', function ( $graphs ) {
	if ( ! is_array( $graphs ) ) return $graphs;
	foreach ( $graphs as &$node ) {
		if ( ! is_array( $node ) || ! isset( $node['@type'] ) || 'Organization' !== $node['@type'] ) continue;
		$node['address'] = array(
			'@type'           => 'PostalAddress',
			'streetAddress'   => '506 Shaw Rd Unit 303',
			'addressLocality' => 'Sterling',
			'addressRegion'   => 'VA',
			'postalCode'      => '20166',
			'addressCountry'  => 'US',
		);
		if ( empty( $node['email'] ) ) $node['email'] = 'info@knkcar.com';
		$node['contactPoint'] = array(
			'@type'       => 'ContactPoint',
			'contactType' => 'customer service',
			'email'       => 'info@knkcar.com',
			'url'         => home_url( '/contact-us/' ),
		);
	}
	unset( $node );
	return $graphs;
} );

/* 2. robots.txt: say how content may be used (runs after All in One SEO, which builds robots.txt at priority 10000). */
add_filter( 'robots_txt', function ( $output ) {
	if ( false !== stripos( $output, 'Content-Signal' ) ) return $output;
	$line = 'Content-Signal: search=yes, ai-input=yes, ai-train=yes';
	$new  = preg_replace( '/^(User-agent:\s*\*\s*)$/mi', "$1\n" . $line, $output, 1, $count );
	return $count ? $new : "User-agent: *\n" . $line . "\n\n" . $output;
}, 10050 );

/* 3. Markdown version of a page when an agent asks for it with "Accept: text/markdown". Browsers never send that. */
function knk_md_inline( DOMNode $node ) {
	$out = '';
	foreach ( $node->childNodes as $child ) {
		if ( XML_TEXT_NODE === $child->nodeType ) {
			$out .= preg_replace( '/\s+/u', ' ', $child->nodeValue );
			continue;
		}
		if ( XML_ELEMENT_NODE !== $child->nodeType ) continue;
		$tag = strtolower( $child->nodeName );
		if ( in_array( $tag, array( 'script', 'style', 'noscript', 'svg', 'button', 'input', 'textarea', 'select', 'form', 'iframe' ), true ) ) continue;
		switch ( $tag ) {
			case 'br':
				$out .= "  \n";
				break;
			case 'strong':
			case 'b':
				$t    = trim( knk_md_inline( $child ) );
				$out .= '' === $t ? '' : '**' . $t . '**';
				break;
			case 'em':
			case 'i':
				$t    = trim( knk_md_inline( $child ) );
				$out .= '' === $t ? '' : '*' . $t . '*';
				break;
			case 'img':
				$src = $child->getAttribute( 'src' );
				if ( $src ) $out .= '![' . trim( $child->getAttribute( 'alt' ) ) . '](' . $src . ')';
				break;
			case 'a':
				$href = $child->getAttribute( 'href' );
				$t    = trim( knk_md_inline( $child ) );
				$out .= ( '' !== $t && $href ) ? '[' . $t . '](' . $href . ')' : $t;
				break;
			default:
				$out .= knk_md_inline( $child );
		}
	}
	return $out;
}

function knk_md_blocks( DOMNode $node, &$lines ) {
	foreach ( $node->childNodes as $child ) {
		if ( XML_ELEMENT_NODE !== $child->nodeType ) {
			if ( XML_TEXT_NODE === $child->nodeType && '' !== trim( $child->nodeValue ) ) $lines[] = trim( preg_replace( '/\s+/u', ' ', $child->nodeValue ) );
			continue;
		}
		$tag = strtolower( $child->nodeName );
		if ( in_array( $tag, array( 'script', 'style', 'noscript', 'svg', 'form', 'iframe', 'button' ), true ) ) continue;
		if ( preg_match( '/^h([1-6])$/', $tag, $m ) ) {
			$t = trim( knk_md_inline( $child ) );
			if ( '' !== $t ) $lines[] = str_repeat( '#', (int) $m[1] ) . ' ' . $t;
		} elseif ( 'p' === $tag ) {
			$t = trim( knk_md_inline( $child ) );
			if ( '' !== $t ) $lines[] = $t;
		} elseif ( 'ul' === $tag || 'ol' === $tag ) {
			$i     = 1;
			$items = array();
			foreach ( $child->childNodes as $li ) {
				if ( XML_ELEMENT_NODE !== $li->nodeType || 'li' !== strtolower( $li->nodeName ) ) continue;
				$t = trim( knk_md_inline( $li ) );
				if ( '' === $t ) continue;
				$items[] = ( 'ol' === $tag ? ( $i++ ) . '. ' : '- ' ) . $t;
			}
			if ( $items ) $lines[] = implode( "\n", $items );
		} elseif ( 'img' === $tag || 'a' === $tag ) {
			$wrap = $child->ownerDocument->createElement( 'span' );
			$wrap->appendChild( $child->cloneNode( true ) );
			$t = trim( knk_md_inline( $wrap ) );
			if ( '' !== $t ) $lines[] = $t;
		} else {
			knk_md_blocks( $child, $lines );
		}
	}
}

function knk_html_to_markdown( $html ) {
	if ( ! class_exists( 'DOMDocument' ) ) return trim( wp_strip_all_tags( $html ) );
	$doc = new DOMDocument();
	libxml_use_internal_errors( true );
	$doc->loadHTML( '<?xml encoding="utf-8"?><div id="knk-md-root">' . $html . '</div>' );
	libxml_clear_errors();
	$root  = $doc->getElementById( 'knk-md-root' );
	$lines = array();
	if ( $root ) knk_md_blocks( $root, $lines );
	$md = implode( "\n\n", array_filter( array_map( 'trim', $lines ), 'strlen' ) );
	return trim( preg_replace( "/\n{3,}/", "\n\n", $md ) );
}

add_action( 'template_redirect', function () {
	$accept = isset( $_SERVER['HTTP_ACCEPT'] ) ? strtolower( (string) wp_unslash( $_SERVER['HTTP_ACCEPT'] ) ) : '';
	if ( false === strpos( $accept, 'text/markdown' ) ) return;
	if ( ! ( is_front_page() || is_singular( 'page' ) ) ) return;
	$post = get_queried_object();
	if ( ! ( $post instanceof WP_Post ) ) return;
	$body = knk_html_to_markdown( apply_filters( 'the_content', $post->post_content ) );
	$head = '> ' . html_entity_decode( get_bloginfo( 'name' ), ENT_QUOTES, 'UTF-8' ) . ' - ' . get_permalink( $post ) . "\n";
	if ( has_excerpt( $post ) ) $head .= '> ' . trim( get_the_excerpt( $post ) ) . "\n";
	status_header( 200 );
	header( 'Content-Type: text/markdown; charset=utf-8' );
	header( 'Vary: Accept' );
	header( 'Cache-Control: no-store' );
	header( 'X-Robots-Tag: noindex' );
	echo $head . "\n" . $body . "\n"; // phpcs:ignore WordPress.Security.EscapeOutput
	exit;
}, 0 );

/* 4. WebMCP: describe the contact forms so in-browser AI agents can use them (declarative form attributes). */
add_action( 'wp_footer', function () {
	?>
<script>
(function(){
  document.querySelectorAll('form.et_pb_contact_form').forEach(function(f){
    if (f.hasAttribute('toolname')) return;
    f.setAttribute('toolname', 'contact_knk_auto_accessories');
    f.setAttribute('tooldescription', 'Send a message to K&K Auto Accessories (product support, orders or business inquiries). Fill in your name, last name (optional), email and message, answer the simple math question, then submit.');
    f.querySelectorAll('input[placeholder], textarea[placeholder]').forEach(function(el){
      if (!el.hasAttribute('toolparamdescription')) el.setAttribute('toolparamdescription', el.getAttribute('placeholder'));
    });
  });
})();
</script>
	<?php
}, 99 );
