<?php
/**
 * Plugin Name: K&K site tweaks
 * Description: Organization schema address/contact, robots.txt Content-Signal, Markdown versions of pages for AI agents (Accept: text/markdown) and WebMCP labels on the contact forms. Source: knkcar-migration kit (GitHub ayberik/qwe).
 * Version: 1.2.2
 */
if ( ! defined( 'ABSPATH' ) ) exit;

/* 0. Pages built with Divi 5 block markup (created through the API) get Divi's builder settings automatically. */
add_action( 'save_post_page', function ( $post_id, $post ) {
	if ( wp_is_post_revision( $post_id ) || wp_is_post_autosave( $post_id ) ) return;
	if ( false === strpos( (string) $post->post_content, 'wp:divi/placeholder' ) ) return;
	if ( 'on' === get_post_meta( $post_id, '_et_pb_use_builder', true ) ) return;
	update_post_meta( $post_id, '_et_pb_use_builder', 'on' );
	update_post_meta( $post_id, '_et_pb_page_layout', 'et_full_width_page' );
	update_post_meta( $post_id, '_et_pb_show_title', 'off' );
	update_post_meta( $post_id, '_et_pb_side_nav', 'off' );
	update_post_meta( $post_id, '_et_pb_built_for_post_type', 'page' );
}, 10, 2 );

/* Product facts for the three product pages (only facts published on the site). */
function knk_products() {
	$brand = array( '@type' => 'Brand', 'name' => 'K&K Auto Accessories' );
	return array(
		109 => array(
			'name'               => 'K&K Snow Socks Pro Series',
			'image'              => 'https://knkcar.com/wp-content/uploads/2026/11/knk-snow-socks-urun-resim-2-min.jpg',
			'category'           => 'Tire snow socks (textile traction devices)',
			'material'           => 'High-tensile technical fabric with Kevlar stitching',
			'brand'              => $brand,
			'additionalProperty' => array(
				array( '@type' => 'PropertyValue', 'name' => 'Certification', 'value' => 'EN 16662-1, DAkkS certified' ),
				array( '@type' => 'PropertyValue', 'name' => 'Colorado DOT Approved Alternate Traction Device', 'value' => 'Ref #5501-22' ),
				array( '@type' => 'PropertyValue', 'name' => 'California Vehicle Code', 'value' => 'Complies with CVC Section 605' ),
				array( '@type' => 'PropertyValue', 'name' => 'SAE class', 'value' => 'Class S (low wheel-well clearance vehicles)' ),
				array( '@type' => 'PropertyValue', 'name' => 'Sizes', 'value' => 'Medium, Large, XLarge, XXLarge, 3XLarge, 4XLarge' ),
				array( '@type' => 'PropertyValue', 'name' => 'Maximum speed', 'value' => '25 mph' ),
				array( '@type' => 'PropertyValue', 'name' => 'Tread color', 'value' => 'Black' ),
			),
		),
		108 => array(
			'name'     => 'K&K Automotive Universal Fit Floor Mats',
			'image'    => 'https://knkcar.com/wp-content/uploads/2026/11/knk-91nx5uovuxs._ac_sl1500_.jpg',
			'category' => 'Car floor mats',
			'brand'    => $brand,
		),
		110 => array(
			'name'     => 'K&K Automotive Cross-Country Trunk Bike Rack',
			'image'    => 'https://knkcar.com/wp-content/uploads/2026/11/knk-51a3plen6vl.jpg',
			'category' => 'Trunk-mount bike racks',
			'brand'    => $brand,
		),
	);
}

add_filter( 'aioseo_schema_output', function ( $graphs ) {
	if ( ! is_array( $graphs ) || ! is_page() ) return $graphs;
	$products = knk_products();
	$id       = get_queried_object_id();
	if ( empty( $products[ $id ] ) ) return $graphs;
	$p                 = $products[ $id ];
	$p['@type']        = 'Product';
	$p['@id']          = get_permalink( $id ) . '#product';
	$p['url']          = get_permalink( $id );
	$p['description']  = wp_strip_all_tags( get_the_excerpt( $id ) );
	$p['manufacturer'] = array( '@id' => home_url( '/#organization' ) );
	$graphs[]          = $p;
	return $graphs;
}, 20 );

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
		// Official profiles, so search engines and AI tools connect the brand across sites.
		$profiles        = array(
			'https://www.facebook.com/profile.php?id=100090759360831',
			'https://twitter.com/knk_accessories',
			'https://www.instagram.com/knk_accessory',
			'https://www.youtube.com/@knkautoaccessories',
		);
		$node['sameAs'] = array_values( array_unique( array_merge( isset( $node['sameAs'] ) ? (array) $node['sameAs'] : array(), $profiles ) ) );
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
