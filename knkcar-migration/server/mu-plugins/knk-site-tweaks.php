<?php
/**
 * Plugin Name: K&K site tweaks
 * Description: Organization schema address/contact, robots.txt Content-Signal, Markdown versions of pages for AI agents (Accept: text/markdown) and WebMCP labels on the contact forms, the tire size finder, the sliders, and the fixed "Find My Size & Buy" button. Source: knkcar-migration kit (GitHub ayberik/qwe).
 * Version: 1.18.0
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

/* 5. Tire size finder (replaces the knksnowsocks.com iframe). A page shows it wherever its content has <div class="knk-sf"></div>.
      Same rule as knksnowsocks.com: the tire's circumference in mm decides the size (checked against it on 2026-11-30).
      "See all tire sizes that fit <size>" (owner, 2026-12-05: no new tab) scrolls down to that size's chart on the page: the
      size charts slider turns to it (Snow Socks), or the chart grid scrolls to it (Find Your Size, /size/; on computers and
      tablets, where the grid shows the charts three across, it also opens the chart large over the page). A page without
      the charts (home) shows the chart over the page. The charts are the owner's Amazon size charts (media 251-256). */
/* The in-store size page (owner, 2026-12-02): https://knkcar.com/size/ (page 243, "Find Your Size (Store)", the owner's copy
   of find-your-size for shop customers). It must not mention buying on Amazon or Walmart: the size finder shows the size only
   (no store links in its data either) and the fixed button just says "Find My Size". */
function knk_is_store_page() {
	return is_page( array( 243, 'size' ) );
}

function knk_sf_data() {
	$d = array(
		'metric' => array( 'width' => array( 155, 165, 175, 185, 195, 205, 215, 225, 235, 245, 255, 265, 275, 285, 295, 305, 315, 325, 335, 345, 355, 375, 385, 405 ), 'aspect' => array( 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95 ), 'rim' => array( 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26 ) ),
		'inch' => array( 'diameter' => array( 21, 22, 23, 24, 24.5, 25, 26, 27, 27.5, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 42 ), 'width' => array( 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10, 10.5, 11, 11.5, 12, 12.5, 13, 13.5, 14, 14.5, 15, 15.5, 16, 16.5 ), 'rim' => array( 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26 ) ),
		'max' => 2859.95,
		'contact' => '/contact-us/',
		'sizes' => array(
			array( 'code' => 'XS', 'name' => 'X-Small', 'min' => 1619.3, 'amazon' => 'https://www.amazon.com/dp/B0CTLTDJTT?th=1', 'walmart' => '', 'chart' => '' ),
			array( 'code' => 'S', 'name' => 'Small', 'min' => 1719.85, 'amazon' => 'https://www.amazon.com/dp/B0CTLPWDVT?maas=maas_adg_ECBFFF96A99FB27116B49D1D793F3CCB_afap_abs&ref_=aa_maas&tag=maas', 'walmart' => '', 'chart' => '' ),
			array( 'code' => 'M', 'name' => 'Medium', 'min' => 1880.1, 'amazon' => 'https://www.amazon.com/dp/B0BH7KFYBG?maas=maas_adg_E308CDE15B95A00B53C1C62EBD35EA41_afap_abs&ref_=aa_maas&tag=maas', 'walmart' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_327768740_g92ue_dd3cn71_4E073520639443659208E76FFBA695A0&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F2207145545%3FselectedSellerId%3D101114559%26selectedOfferId%3D4E073520639443659208E76FFBA695A0', 'chart' => '/wp-content/uploads/2026/12/KandK_M_Amazon_Size_Chart.png' ),
			array( 'code' => 'L', 'name' => 'Large', 'min' => 2019.85, 'amazon' => 'https://www.amazon.com/dp/B0BH8CKBZS?maas=maas_adg_4B2D88173D860C0B4A7631B30790EA1B_afap_abs&ref_=aa_maas&tag=maas', 'walmart' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_327768740_zsyu4_u0vc9gi_DF8373C1DFDC4791A01A9766EC195F84&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F1144748728%3FselectedSellerId%3D101114559%26selectedOfferId%3DDF8373C1DFDC4791A01A9766EC195F84', 'chart' => '/wp-content/uploads/2026/12/KandK_L_Amazon_Size_Chart.png' ),
			array( 'code' => 'XL', 'name' => 'X-Large', 'min' => 2169.9, 'amazon' => 'https://www.amazon.com/dp/B0BH87DFPJ?maas=maas_adg_B1E95DB59B465A8BB1CFE435BB0669C2_afap_abs&ref_=aa_maas&tag=maas', 'walmart' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_327768740_9tkk8_dvbvz1z_5BF0CBE273594021A028D2BBB99A6358&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F2065134182%3FselectedSellerId%3D101114559%26selectedOfferId%3D5BF0CBE273594021A028D2BBB99A6358', 'chart' => '/wp-content/uploads/2026/12/KandK_XL_Amazon_Size_Chart.png' ),
			array( 'code' => 'XXL', 'name' => 'XX-Large', 'min' => 2322.45, 'amazon' => 'https://www.amazon.com/dp/B0BH8Q2BJ2?maas=maas_adg_D9933EDAFA35D3E0E8AAC26E22CF2043_afap_abs&ref_=aa_maas&tag=maas', 'walmart' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_327768740_3bud7_1zif9l7_B2AE915B4E60496280F8211D82EA8A30&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F2400084369%3FselectedSellerId%3D101114559%26selectedOfferId%3DB2AE915B4E60496280F8211D82EA8A30', 'chart' => '/wp-content/uploads/2026/12/KandK_XXL_Amazon_Size_Chart.png' ),
			array( 'code' => '3XL', 'name' => '3X-Large', 'min' => 2460.05, 'amazon' => 'https://www.amazon.com/dp/B0CJ9W89GC?maas=maas_adg_F145A75C0D56C342C59D91EFAAB98666_afap_abs&ref_=aa_maas&tag=maas', 'walmart' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_327768740_e0txz_l9elmp9_A95285AFF0643C35B1C4A2BF91DC7FEC&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F5116640957%3FselectedSellerId%3D101114559%26selectedOfferId%3DA95285AFF0643C35B1C4A2BF91DC7FEC', 'chart' => '/wp-content/uploads/2026/12/KandK_3XL_Amazon_Size_Chart.png' ),
			array( 'code' => '4XL', 'name' => '4X-Large', 'min' => 2669.9, 'amazon' => 'https://www.amazon.com/dp/B0DGTJJXS8?maas=maas_adg_F49E62853E14F47A61AE7BEA08195856_afap_abs&ref_=aa_maas&tag=maas', 'walmart' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_327768740_28mig_kjheud0_D651161AB9DB37709507700819A82ACF&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F11804120854%3FselectedSellerId%3D101114559%26selectedOfferId%3DD651161AB9DB37709507700819A82ACF', 'chart' => '/wp-content/uploads/2026/12/KandK_4XL_Amazon_Size_Chart.png' ),
		),
	);
	if ( knk_is_store_page() ) {
		$d['store'] = true;
		foreach ( $d['sizes'] as $n => $size ) { $d['sizes'][ $n ]['amazon'] = ''; $d['sizes'][ $n ]['walmart'] = ''; }
	}
	return $d;
}
add_action( 'wp_footer', function () {
	if ( ! is_singular() ) return;
	$post = get_queried_object();
	if ( ! ( $post instanceof WP_Post ) || false === strpos( (string) $post->post_content, 'knk-sf' ) ) return;
	?>
<style>
.knk-sf{max-width:760px;margin:0 auto;text-align:left}
.knk-sf .knk-sf__card{background:#fff;border-radius:14px;padding:24px;box-shadow:0 8px 28px rgba(0,0,0,.18);color:#1d1e20;font-family:'DM Sans',sans-serif}
.knk-sf .knk-sf__card p{color:#1d1e20;margin:0;padding:0}
.knk-sf .knk-sf__modes{display:flex;gap:8px;margin-bottom:16px}
.knk-sf .knk-sf__mode{flex:1;border:2px solid #dfe3ee;background:#f4f6fb;border-radius:10px;padding:10px 6px;font:700 15px 'DM Sans',sans-serif;color:#101a6e;cursor:pointer;line-height:1.3}
.knk-sf .knk-sf__mode small{display:block;font-weight:500;color:#5d6478;font-size:12px}
.knk-sf .knk-sf__mode.is-on{border-color:#101a6e;background:#101a6e;color:#fff}
.knk-sf .knk-sf__mode.is-on small{color:#cfd5ff}
.knk-sf .knk-sf__fields{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:16px}
.knk-sf .knk-sf__fields[hidden]{display:none}
.knk-sf .knk-sf__fields label{display:flex;flex-direction:column;gap:6px;font:600 13px 'DM Sans',sans-serif;color:#5d6478}
.knk-sf .knk-sf__fields select{height:48px;border:2px solid #dfe3ee;border-radius:10px;padding:0 10px;font:700 17px 'DM Sans',sans-serif;color:#1d1e20;background:#fff;width:100%}
.knk-sf .knk-sf__fields select:focus{border-color:#101a6e;outline:none}
.knk-sf .knk-sf__card p.knk-sf__tire{margin:0 0 14px;font-size:15px;color:#5d6478}
.knk-sf .knk-sf__tire b{color:#101a6e;font-size:20px;letter-spacing:.5px}
.knk-sf .knk-sf__card p.knk-sf__tire[hidden]{display:none}
.knk-sf .knk-sf__go{width:100%;min-height:54px;padding:12px 16px;border:0;border-radius:10px;background:#d7262e;color:#fff;font:700 18px/1.3 'DM Sans',sans-serif;cursor:pointer}
.knk-sf .knk-sf__go:hover{opacity:.92}
.knk-sf .knk-sf__card p.knk-sf__msg{color:#d7262e;font-weight:600;margin-top:8px}
.knk-sf .knk-sf__result{margin-top:20px;border-top:1px solid #dfe3ee;padding-top:16px}
.knk-sf .knk-sf__result:empty{display:none}
@keyframes knkFlash{0%,45%{box-shadow:0 0 0 4px #d7262e}100%{box-shadow:0 0 0 4px rgba(215,38,46,0)}}
.knk-flash{animation:knkFlash 2.4s ease-out 1}
.knk-sf-lb{position:fixed;top:0;left:0;right:0;bottom:0;z-index:100000;background:rgba(10,14,40,.92);display:flex;align-items:center;justify-content:center;padding:24px;cursor:zoom-out}
.knk-sf-lb img{max-width:100%;max-height:100%;object-fit:contain;border-radius:8px;background:#fff}
.knk-sf-lb button{position:absolute;top:10px;right:16px;font:400 40px/1 sans-serif;color:#fff;background:none;border:0;cursor:pointer}
.knk-sf .knk-sf__card p.knk-sf__label{color:#5d6478;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.06em}
.knk-sf .knk-sf__card p.knk-sf__size{margin:4px 0 12px;font:400 32px 'Krona One','DM Sans',sans-serif;color:#101a6e;line-height:1.2}
.knk-sf .knk-sf__card p.knk-sf__size--none{font-size:20px}
.knk-sf .knk-sf__scale{display:flex;gap:4px;margin:0 0 14px}
.knk-sf .knk-sf__scale span{flex:1;text-align:center;padding:6px 0;border-radius:6px;background:#eef1f7;font:700 13px 'DM Sans',sans-serif;color:#5d6478}
.knk-sf .knk-sf__scale span.is-on{background:#d7262e;color:#fff}
.knk-sf .knk-sf__card p.knk-sf__more{margin-top:6px;font-size:15px}
.knk-sf .knk-sf__card a{color:#d7262e;text-decoration:underline;font-weight:600}
.knk-sf .knk-sf__card .knk-buy a{text-decoration:none;color:#fff}
@media (max-width:600px){.knk-sf .knk-sf__go{font-size:16px}.knk-sf .knk-sf__card{padding:16px}.knk-sf .knk-sf__fields{gap:6px}.knk-sf .knk-sf__fields select{font-size:16px;padding:0 6px}.knk-sf .knk-sf__card p.knk-sf__size{font-size:26px}.knk-sf .knk-sf__scale span{font-size:11px}}
</style>
<script>
window.KNK_SF = <?php echo wp_json_encode( knk_sf_data(), JSON_UNESCAPED_SLASHES ); ?>;
(function () {
	var D = window.KNK_SF; if (!D) return;
	function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
	function field(id, label, list) {
		var h = '<label for="' + id + '">' + label + '<select id="' + id + '"><option value="">Select</option>';
		for (var i = 0; i < list.length; i++) h += '<option value="' + list[i] + '">' + list[i] + '</option>';
		return h + '</select></label>';
	}
	function sizeFor(c) {
		if (c < D.sizes[0].min || c >= D.max) return null;
		var hit = null;
		for (var i = 0; i < D.sizes.length; i++) if (c >= D.sizes[i].min) hit = D.sizes[i];
		return hit;
	}
	function resultHtml(s, t) {
		var scale = '';
		for (var i = 0; i < D.sizes.length; i++) scale += '<span' + (D.sizes[i].code === s.code ? ' class="is-on"' : '') + '>' + D.sizes[i].code + '</span>';
		return '<p class="knk-sf__label">Your K&amp;K Snow Socks size for ' + esc(t) + '</p>' +
			'<p class="knk-sf__size">' + esc(s.name) + '</p>' +
			'<div class="knk-sf__scale" aria-hidden="true">' + scale + '</div>' +
			(s.amazon ? '<div class="knk-buy"><a class="knk-buy__btn knk-buy__btn--amazon" href="' + esc(s.amazon) + '" target="_blank" rel="noopener sponsored">Buy on Amazon</a>' +
			(s.walmart ? '<a class="knk-buy__btn knk-buy__btn--walmart" href="' + esc(s.walmart) + '" target="_blank" rel="noopener sponsored">Buy on Walmart</a>' : '') + '</div>' : '') +
			(s.chart ? '<p class="knk-sf__more"><a class="knk-sf__chart" href="#size-charts" data-chart="' + esc(s.chart) + '">See all tire sizes that fit ' + esc(s.name) + '</a></p>'
				: (s.amazon ? '<p class="knk-sf__more">' + esc(s.name) + ' is sold on Amazon.</p>' : ''));
	}
	function noneHtml(t) {
		return '<p class="knk-sf__size knk-sf__size--none">We couldn&rsquo;t find a size for this tire</p>' +
			'<p>' + esc(t) + ' is outside the range of our snow sock sizes. Please double-check your tire size, or <a href="' + esc(D.contact) + '">contact us</a> and we&rsquo;ll help you choose.</p>';
	}
	function build(root, n) {
		var p = 'knk-sf-' + n + '-', mode = 'metric';
		root.innerHTML = '<div class="knk-sf__card">' +
			'<div class="knk-sf__modes" role="group" aria-label="Tire size format">' +
			'<button type="button" class="knk-sf__mode is-on" data-mode="metric" aria-pressed="true">Metric<small>205/55R16</small></button>' +
			'<button type="button" class="knk-sf__mode" data-mode="inch" aria-pressed="false">Inch<small>33x12.5R15</small></button></div>' +
			'<div class="knk-sf__fields" data-fields="metric">' + field(p + 'mw', 'Width (mm)', D.metric.width) + field(p + 'mar', 'Aspect ratio', D.metric.aspect) + field(p + 'mrim', 'Rim (inch)', D.metric.rim) + '</div>' +
			'<div class="knk-sf__fields" data-fields="inch" hidden>' + field(p + 'iw', 'Diameter (in)', D.inch.diameter) + field(p + 'iar', 'Width (in)', D.inch.width) + field(p + 'irim', 'Rim (inch)', D.inch.rim) + '</div>' +
			'<p class="knk-sf__tire" hidden>Your tire: <b data-tire></b></p>' +
			'<button type="button" class="knk-sf__go">' + (D.store ? 'Find My Size' : 'Find My Size &amp; Buy on Amazon or Walmart') + '</button>' +
			'<p class="knk-sf__msg" hidden>Please select all three values.</p>' +
			'<div class="knk-sf__result" aria-live="polite"></div></div>';
		var sets = { metric: root.querySelector('[data-fields="metric"]'), inch: root.querySelector('[data-fields="inch"]') };
		var tireEl = root.querySelector('[data-tire]'), msg = root.querySelector('.knk-sf__msg'), out = root.querySelector('.knk-sf__result');
		var modes = root.querySelectorAll('.knk-sf__mode'), selects = root.querySelectorAll('select');
		function vals() { var s = sets[mode].querySelectorAll('select'), v = []; for (var i = 0; i < s.length; i++) v.push(s[i].value); return v; }
		function tire(v) { return mode === 'metric' ? v[0] + '/' + v[1] + 'R' + v[2] : v[0] + 'x' + v[1] + 'R' + v[2]; }
		function update() { var v = vals(), done = v.indexOf('') === -1; tireEl.parentNode.hidden = !done; tireEl.textContent = done ? tire(v) : ''; }
		for (var i = 0; i < modes.length; i++) modes[i].addEventListener('click', function () {
			mode = this.getAttribute('data-mode');
			for (var j = 0; j < modes.length; j++) { var on = modes[j] === this; modes[j].className = 'knk-sf__mode' + (on ? ' is-on' : ''); modes[j].setAttribute('aria-pressed', on ? 'true' : 'false'); }
			sets.metric.hidden = mode !== 'metric'; sets.inch.hidden = mode !== 'inch';
			msg.hidden = true; out.innerHTML = ''; update();
		});
		for (var k = 0; k < selects.length; k++) selects[k].addEventListener('change', function () { msg.hidden = true; update(); });
		root.querySelector('.knk-sf__go').addEventListener('click', function () {
			var v = vals();
			if (v.indexOf('') !== -1) { msg.hidden = false; return; }
			msg.hidden = true;
			var x = []; for (var i = 0; i < 3; i++) x.push(parseFloat(v[i]));
			var c = mode === 'metric' ? Math.PI * (x[2] * 25.4 + 2 * x[0] * x[1] / 100) : Math.PI * x[0] * 25.4;
			var s = sizeFor(c), t = tire(v);
			out.innerHTML = s ? resultHtml(s, t) : noneHtml(t);
			if (typeof window.gtag === 'function') window.gtag('event', 'size_finder', { tire_size: t, sock_size: s ? s.code : 'none' });
			var r = out.getBoundingClientRect();
			if (r.top > window.innerHeight - 140 && out.scrollIntoView) out.scrollIntoView({ behavior: 'smooth', block: 'center' });
		});
	}
	/* "See all tire sizes that fit ...": find that chart on the page by its file name (slider or grid image). */
	function chartOnPage(url) {
		var f = String(url || '').split('/').pop().replace(/\.[a-z0-9]+$/i, ''), imgs = document.querySelectorAll('.et_pb_section img');
		if (!f) return null;
		for (var i = 0; i < imgs.length; i++) if (((imgs[i].getAttribute('src') || '') + ' ' + (imgs[i].getAttribute('srcset') || '')).indexOf(f) !== -1) return imgs[i];
		return null;
	}
	function overlay(url, alt, back, done) {
		var o = document.createElement('div');
		o.className = 'knk-sf-lb'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true');
		o.innerHTML = '<img alt=""><button type="button" aria-label="Close">&times;</button>';
		o.querySelector('img').src = url; o.querySelector('img').alt = alt;
		function key(ev) { if (ev.key === 'Escape') close(); }
		function close() {
			if (!o.parentNode) return;
			o.parentNode.removeChild(o); document.removeEventListener('keydown', key);
			try { back.focus({ preventScroll: true }); } catch (err) { back.focus(); }
			if (done) done();
		}
		o.addEventListener('click', close); document.addEventListener('keydown', key);
		document.body.appendChild(o); o.querySelector('button').focus();
	}
	function flash(el) { el.classList.remove('knk-flash'); void el.offsetWidth; el.classList.add('knk-flash'); }
	function headerBottom() {
		var h = document.getElementById('main-header');
		return h && window.getComputedStyle(h).position === 'fixed' ? Math.max(0, h.getBoundingClientRect().bottom) : 0;
	}
	document.addEventListener('click', function (e) {
		var a = e.target && e.target.closest ? e.target.closest('a.knk-sf__chart') : null;
		if (!a) return;
		e.preventDefault();
		var url = a.getAttribute('data-chart'), img = chartOnPage(url);
		if (!img) { overlay(url, a.textContent, a); return; }
		var item = img.closest('.knk-vc__item'), box = img.closest('.knk-zoom') || img.closest('.et_pb_image_wrap') || img;
		if (item) {
			/* Size charts slider (Snow Socks): turn it to this chart, then scroll to the section, or to the slider itself
			   when the section heading and the whole chart do not fit on the screen together (tall charts on computers). */
			var track = item.closest('.knk-vc__track'), vc = item.closest('.knk-vc') || item, sec = item.closest('.et_pb_section') || vc;
			track.scrollLeft += item.getBoundingClientRect().left - track.getBoundingClientRect().left - (parseFloat(window.getComputedStyle(track).paddingLeft) || 0);
			var gap = headerBottom() + 12, sr = sec.getBoundingClientRect(), vr = vc.getBoundingClientRect();
			var y = vr.bottom - sr.top + gap <= window.innerHeight ? sr.top : vr.top;
			window.scrollTo({ top: window.pageYOffset + y - gap, behavior: 'smooth' });
			setTimeout(function () { flash(box); }, 450);
			return;
		}
		/* Chart grid (Find Your Size, /size/): scroll to the chart. Where the grid shows it small (three across on computers and
		   tablets) it also opens large over the page; closing it leaves the visitor at that chart. */
		if (img.getBoundingClientRect().width < Math.min(window.innerWidth - 48, 1254) * 0.6) {
			img.scrollIntoView({ block: 'center' });
			overlay(url, img.alt || a.textContent, img.closest('a') || a, function () { flash(box); });
			return;
		}
		img.scrollIntoView({ behavior: 'smooth', block: 'center' });
		setTimeout(function () { flash(box); }, 450);
	});
	var roots = document.querySelectorAll('.knk-sf');
	for (var i = 0; i < roots.length; i++) build(roots[i], i);
})();
</script>
	<?php
}, 20 );

/* 6. Tighter vertical spacing (owner, 2026-11-30), and long customer reviews cut to 5 lines (see 8).
      Divi 5's defaults are 54px section padding (50px on phones) and 60/40/30px gaps between rows,
      wrapped or stacked columns and modules. */
add_action( 'wp_head', function () {
	echo '<style id="knk-spacing">'
		. '@media (min-width:981px){body{--section-gutter:28px;--module-gutter:16px;--row-gutter-vertical:20px;--section-padding:32px}body .et_pb_section{padding-top:32px;padding-bottom:32px}}'
		. '@media (max-width:980px){body{--section-gutter:24px;--module-gutter:16px;--row-gutter-vertical:20px;--section-padding:28px}body .et_pb_section{padding-top:28px;padding-bottom:28px}body .et_pb_section.knk-hero{padding:24px 0 28px}body .et_pb_section.knk-light{padding:24px 0}}'
		. '@media (min-width:981px){.et_pb_section[id]{scroll-margin-top:90px}#top-menu li ul.sub-menu{width:280px}#top-menu li li a{width:240px}}'
		. 'body .et_pb_section.knk-tight-top{padding-top:0}'
		. '#main-header .et_mobile_menu li a{border-bottom-color:#dfe3ee}'
		. '.knk-review .knk-review-body{display:-webkit-box;-webkit-line-clamp:5;-webkit-box-orient:vertical;overflow:hidden;padding-bottom:0!important}'
		. '.knk-review .knk-review-body.is-open{display:block;overflow:visible}'
		. '.knk-review .knk-more{background:none;border:0;padding:6px 0 0;margin:0;color:#d7262e;font:700 15px "DM Sans",sans-serif;cursor:pointer;text-decoration:underline}'
		. '</style>' . "\n";
}, 110 );

/* 7. Sliders (class "knk-vc"): the YouTube video strip, the infographics slider (knk-vc--2, images open in a
      lightbox) and the customer review slider (knk-vc--reviews); plus click-to-play video cards.
      Cards show a local thumbnail; YouTube loads only when a visitor clicks (privacy-friendly youtube-nocookie.com).
      A card without data-yt simply opens YouTube in a new tab (for videos whose owner turned embedding off). */
add_action( 'wp_footer', function () {
	if ( ! is_singular() ) return;
	$post = get_queried_object();
	if ( ! ( $post instanceof WP_Post ) || false === strpos( (string) $post->post_content, 'knk-vc' ) ) return;
	?>
<style>
.knk-vc{position:relative}
.knk-vc .knk-vc__bar{display:flex;justify-content:flex-end;gap:8px;margin:0 0 10px}
.knk-vc .knk-vc__nav{width:42px;height:42px;border-radius:50%;border:2px solid #101a6e;background:#fff;color:#101a6e;font:700 26px/1 'DM Sans',sans-serif;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0 0 4px}
.knk-vc .knk-vc__nav:hover{background:#101a6e;color:#fff}
.knk-vc .knk-vc__nav:disabled{opacity:.3;cursor:default;background:#fff;color:#101a6e}
.knk-vc .knk-vc__track{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;padding:2px 2px 14px;scrollbar-width:thin}
.knk-vc .knk-vc__item{flex:0 0 calc((100% - 36px)/3);min-width:0;scroll-snap-align:start}
.knk-vc .knk-vc__media{position:relative;aspect-ratio:16/9;border-radius:12px;overflow:hidden;background:#101a6e}
.knk-vc .knk-vc__play{display:block;width:100%;height:100%}
.knk-vc .knk-vc__media img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .25s}
.knk-vc .knk-vc__play:hover img{transform:scale(1.03)}
.knk-vc .knk-vc__media iframe{position:absolute;top:0;left:0;width:100%;height:100%;border:0}
.knk-vc .knk-vc__btn{position:absolute;left:50%;top:50%;width:64px;height:44px;margin:-22px 0 0 -32px;background:#d7262e;border-radius:12px;box-shadow:0 4px 14px rgba(0,0,0,.35)}
.knk-vc .knk-vc__btn:after{content:"";position:absolute;left:26px;top:12px;border-style:solid;border-width:10px 0 10px 16px;border-color:transparent transparent transparent #fff}
.knk-vc p.knk-vc__title{margin:10px 0 2px;padding:0;font:700 15px/1.35 'DM Sans',sans-serif;color:#1d1e20;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.knk-vc p.knk-vc__meta{margin:0;padding:0;font:500 13px/1.4 'DM Sans',sans-serif;color:#5d6478}
p.knk-vc__note{font-size:14px;font-style:italic;color:#5d6478;margin-top:4px}
.knk-vc.knk-vc--2 .knk-vc__item{flex-basis:calc((100% - 18px)/2)}
.knk-vc.knk-vc--1 .knk-vc__item{flex-basis:100%}
.knk-vc.knk-vc--charts .knk-zoom{aspect-ratio:auto;background:none}
.knk-vc.knk-vc--charts .knk-zoom img{height:auto;object-fit:fill}
.knk-vc .knk-zoom{display:block;aspect-ratio:16/10;border-radius:12px;overflow:hidden;background:#fff;cursor:zoom-in;box-shadow:0 4px 18px rgba(0,0,0,.06)}
.knk-vc .knk-zoom img{width:100%;height:100%;object-fit:contain;display:block}
.knk-vc.knk-vc--reviews .knk-vc__track{align-items:flex-start}
.knk-vc .knk-review-card{background:#fff;border-radius:14px;padding:22px;box-shadow:0 4px 18px rgba(0,0,0,.06)}
.knk-hero-pic{display:block;cursor:zoom-in}.knk-hero-pic img{display:block;width:100%;height:auto;border-radius:12px}
@media (min-width:768px){.knk-hero-pic{max-width:760px;margin-left:auto;margin-right:auto}}
@media (max-width:767px){.knk-hero-pic{cursor:default;margin-left:-7vw;margin-right:-7vw}}
.knk-lb{position:fixed;top:0;left:0;right:0;bottom:0;z-index:100000;background:rgba(10,14,40,.92);display:flex;align-items:center;justify-content:center;padding:24px;cursor:zoom-out}
.knk-lb img{max-width:100%;max-height:100%;object-fit:contain;border-radius:8px}
.knk-lb .knk-lb__x{position:absolute;top:10px;right:16px;font:400 40px/1 sans-serif;color:#fff;background:none;border:0;cursor:pointer}
@media (max-width:980px){.knk-vc .knk-vc__item{flex-basis:calc((100% - 18px)/2)}}
@media (max-width:600px){.knk-vc.knk-vc--1 .knk-vc__item{flex-basis:92%}.knk-vc .knk-vc__bar{display:none}.knk-vc .knk-vc__item,.knk-vc.knk-vc--2 .knk-vc__item{flex-basis:86%}.knk-vc .knk-vc__track{gap:12px}}
</style>
<script>
(function () {
	function restore(except) {
		var playing = document.querySelectorAll('.knk-vc__media.is-playing');
		for (var i = 0; i < playing.length; i++) if (playing[i] !== except) { playing[i].innerHTML = playing[i].getAttribute('data-html'); playing[i].className = 'knk-vc__media'; }
	}
	document.addEventListener('click', function (e) {
		var a = e.target && e.target.closest ? e.target.closest('.knk-vc__play') : null;
		if (!a) return;
		var m = a.parentNode, id = m.getAttribute('data-yt');
		if (!id) return;
		e.preventDefault();
		restore(m);
		m.setAttribute('data-html', m.innerHTML);
		m.className = 'knk-vc__media is-playing';
		var t = (a.getAttribute('aria-label') || 'YouTube video').replace(/"/g, '&quot;');
		m.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0" title="' + t + '" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen></iframe>';
	});
	document.addEventListener('click', function (e) {
		var z = e.target && e.target.closest ? e.target.closest('.knk-zoom') : null;
		if (!z) return;
		e.preventDefault();
		if (z.classList.contains('knk-hero-pic') && window.matchMedia('(max-width: 767px)').matches) return;
		var o = document.createElement('div'), small = z.querySelector('img');
		o.className = 'knk-lb'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true');
		o.innerHTML = '<img alt=""><button type="button" class="knk-lb__x" aria-label="Close">&times;</button>';
		o.querySelector('img').src = z.getAttribute('href');
		o.querySelector('img').alt = small ? small.alt : '';
		function key(ev) { if (ev.key === 'Escape') close(); }
		function close() { if (o.parentNode) o.parentNode.removeChild(o); document.removeEventListener('keydown', key); z.focus(); }
		o.addEventListener('click', close);
		document.addEventListener('keydown', key);
		document.body.appendChild(o);
		o.querySelector('.knk-lb__x').focus();
	});
	var strips = document.querySelectorAll('.knk-vc');
	for (var i = 0; i < strips.length; i++) (function (vc) {
		var track = vc.querySelector('.knk-vc__track'), navs = vc.querySelectorAll('.knk-vc__nav');
		if (!track || navs.length < 2) return;
		function upd() { var max = track.scrollWidth - track.clientWidth - 2; navs[0].disabled = track.scrollLeft <= 2; navs[1].disabled = track.scrollLeft >= max; }
		for (var j = 0; j < navs.length; j++) navs[j].addEventListener('click', function () { track.scrollBy({ left: (+this.getAttribute('data-dir')) * track.clientWidth * 0.9, behavior: 'smooth' }); });
		track.addEventListener('scroll', function () { window.requestAnimationFrame(upd); }, { passive: true });
		window.addEventListener('resize', upd); upd();
	})(strips[i]);
})();
</script>
	<?php
}, 20 );


/* 8. "Read more" under customer reviews that are longer than 5 lines (the cut is CSS in 6). */
add_action( 'wp_footer', function () {
	if ( ! is_singular() ) return;
	$post = get_queried_object();
	if ( ! ( $post instanceof WP_Post ) || false === strpos( (string) $post->post_content, 'knk-review' ) ) return;
	?>
<script>
(function () {
	function init() {
		var bodies = document.querySelectorAll('.knk-review .knk-review-body');
		for (var i = 0; i < bodies.length; i++) (function (p) {
			if (p.getAttribute('data-more') || p.scrollHeight <= p.clientHeight + 2) return;
			p.setAttribute('data-more', '1');
			var b = document.createElement('button');
			b.type = 'button'; b.className = 'knk-more'; b.textContent = 'Read more'; b.setAttribute('aria-expanded', 'false');
			b.addEventListener('click', function () {
				var open = p.classList.toggle('is-open');
				b.textContent = open ? 'Show less' : 'Read more';
				b.setAttribute('aria-expanded', open ? 'true' : 'false');
			});
			p.parentNode.insertBefore(b, p.nextSibling);
		})(bodies[i]);
	}
	if (document.readyState === 'complete') init(); else window.addEventListener('load', init);
	if (document.fonts && document.fonts.ready) document.fonts.ready.then(init);
})();
</script>
	<?php
}, 20 );

/* 9. A "Find My Size & Buy on Amazon or Walmart" button that stays at the bottom right of the screen and goes to the
      size finder (owner, 2026-11-30; it replaced fixed Buy on Amazon / Walmart buttons, so visitors pick the right size first).
      Phones get a bar along the bottom. The floor mats and bike rack pages keep a "Buy on Amazon" button for their own product.
      Not shown inside the Divi Visual Builder. Moved up for logged-in users, whose screen has Hostinger's "Agent" button there. */
add_action( 'wp_footer', function () {
	if ( isset( $_GET['et_fb'] ) || ( function_exists( 'et_core_is_fb_enabled' ) && et_core_is_fb_enabled() ) ) return;
	$id = (int) get_queried_object_id();
	$own = array( 108 => 'https://www.amazon.com/dp/B08TLMFHQZ?ref=myi_title_dp&th=1',
		110 => 'https://www.amazon.com/dp/B0FBWZRZVB?maas=maas_adg_D33D2CD7467747B60AE64FC03C89DD9B_afap_abs&ref_=aa_maas&tag=maas' );
	$finder = array( 109 => '#size-finder', 112 => '#size-finder', 107 => '#find-your-size' );
	echo '<div class="knk-fbuy">';
	if ( knk_is_store_page() ) {
		echo '<a class="knk-fbuy__btn knk-fbuy__btn--find" href="#size-finder"><b>Find My Size</b></a>';
	} elseif ( isset( $own[ $id ] ) ) {
		printf( '<a class="knk-fbuy__btn knk-fbuy__btn--amazon" href="%s" target="_blank" rel="noopener sponsored">Buy on Amazon</a>', esc_url( $own[ $id ] ) );
	} else {
		printf( '<a class="knk-fbuy__btn knk-fbuy__btn--find" href="%s"><b>Find My Size</b> <span class="knk-fbuy__sub"><span>&amp; Buy on</span> <span>Amazon or Walmart</span></span></a>',
			esc_url( isset( $finder[ $id ] ) ? $finder[ $id ] : home_url( '/snow-socks/#size-finder' ) ) );
	}
	echo '</div>';
	?>
<style id="knk-fbuy-css">
.knk-fbuy{position:fixed;right:20px;bottom:20px;z-index:9990;display:flex}
.knk-fbuy .knk-fbuy__btn{display:flex;flex-direction:column;align-items:center;justify-content:center;min-width:160px;min-height:50px;padding:8px 20px;border-radius:10px;color:#fff!important;font:700 16px/1.2 'DM Sans',sans-serif;text-align:center;text-decoration:none!important}
.knk-fbuy .knk-fbuy__btn--amazon{background:#131921;box-shadow:inset 0 -3px 0 #ff9900,0 6px 18px rgba(0,0,0,.28)}
.knk-fbuy .knk-fbuy__btn--find{background:#d7262e;box-shadow:0 6px 18px rgba(0,0,0,.28)}
.knk-fbuy .knk-fbuy__btn--find b{font-size:18px;font-weight:700}
.knk-fbuy .knk-fbuy__sub{display:block;font-size:15px;font-weight:600;line-height:1.25;margin-top:3px}
.knk-fbuy .knk-fbuy__sub span{display:block}
.knk-fbuy .knk-fbuy__btn:hover{opacity:.92}
@media (min-width:768px){body.admin-bar .knk-fbuy{bottom:100px}body.admin-bar .et_pb_scroll_top.et-pb-icon{bottom:175px}}
@media (max-width:767px){
.knk-fbuy{left:0;right:0;bottom:0;padding:8px 10px calc(8px + env(safe-area-inset-bottom));background:rgba(255,255,255,.97);box-shadow:0 -3px 14px rgba(0,0,0,.14)}
.knk-fbuy .knk-fbuy__btn{flex:1;min-width:0;min-height:50px;padding:6px 10px}
.knk-fbuy .knk-fbuy__btn--find b{font-size:17px}
.knk-fbuy .knk-fbuy__sub{font-size:14px}
.knk-fbuy .knk-fbuy__sub span{display:inline}
body{padding-bottom:calc(66px + env(safe-area-inset-bottom))}
.et_pb_scroll_top.et-pb-icon{bottom:84px}
}
</style>
	<?php
}, 40 );

/* 10. Menu links that jump to a section of a page (the Snow Socks submenu, owner 2026-11-30) are not marked as the current page;
       otherwise WordPress highlights all of them on that page. */
function knk_is_section_link( $item ) {
	return isset( $item->type, $item->url ) && 'custom' === $item->type && false !== strpos( (string) $item->url, '#' );
}
add_filter( 'nav_menu_css_class', function ( $classes, $item ) {
	return knk_is_section_link( $item ) ? array_values( array_diff( (array) $classes, array( 'current-menu-item', 'current_page_item' ) ) ) : $classes;
}, 10, 2 );
add_filter( 'nav_menu_link_attributes', function ( $atts, $item ) {
	if ( knk_is_section_link( $item ) ) unset( $atts['aria-current'] );
	return $atts;
}, 10, 2 );

/* 11. Hidden campaign copy of the Snow Socks page (owner, 2026-12-01): https://knkcar.com/socks/ shows page 109
       with the links of the owner's "TWC" campaign (the name in their Amazon Attribution file; what TWC stands for is not known): Amazon Attribution tags and Walmart affiliate links per size, from the
       owner's TWC_Amazon_Attribution_Tags.csv (copy in knkcar-migration/marketing/twc-attribution-links.csv).
       It is page 109 itself served at a second address, so the owner's edits show up here too, and it is in no menu, sitemap,
       llms.txt or site search. Search engines get noindex (header and meta). Every Amazon/Walmart link of a size that has a
       TWC link is swapped, by product id; XS and S have none yet and keep the normal links. Menu links that jump to a section
       of the Snow Socks page stay on this address; the canonical link still points to /snow-socks/.
       It was at /snowsocks-new/ first; on 2026-12-02 the owner moved it to /socks/. The old address now redirects (301) to
       /socks/ with its query string, so an ad link that still uses it keeps working and keeps its utm tags. */
function knk_twc_links() {
	return array(
		'amazon' => array(
			'B0BH7KFYBG' => 'https://www.amazon.com/dp/B0BH7KFYBG?maas=maas_adg_075724D295D746AE3E9120C2BBB607C7_afap_abs&ref_=aa_maas&tag=maas', // M
			'B0BH8CKBZS' => 'https://www.amazon.com/dp/B0BH8CKBZS?maas=maas_adg_94D2ADCD18B947404C3EC1FBE6C64C6A_afap_abs&ref_=aa_maas&tag=maas', // L
			'B0BH87DFPJ' => 'https://www.amazon.com/dp/B0BH87DFPJ?maas=maas_adg_A94A790442B10F5D09B3EB975CD38F27_afap_abs&ref_=aa_maas&tag=maas', // XL
			'B0BH8Q2BJ2' => 'https://www.amazon.com/dp/B0BH8Q2BJ2?maas=maas_adg_A2D0BE6BE4F04F5C6DF6C92508FAF069_afap_abs&ref_=aa_maas&tag=maas', // XXL
			'B0CJ9W89GC' => 'https://www.amazon.com/dp/B0CJ9W89GC?maas=maas_adg_789F64395B0D8F7EEC04407B3A5919EB_afap_abs&ref_=aa_maas&tag=maas', // 3XL
			'B0DGTJJXS8' => 'https://www.amazon.com/dp/B0DGTJJXS8?maas=maas_adg_965D0D380BEDB3ABCE2A46CAC471DAED_afap_abs&ref_=aa_maas&tag=maas', // 4XL
		),
		'walmart' => array(
			'2207145545' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_590365262_1hror_y5xn4uo_4E073520639443659208E76FFBA695A0&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F2207145545%3FselectedSellerId%3D101114559%26selectedOfferId%3D4E073520639443659208E76FFBA695A0', // M
			'1144748728' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_590365262_6esjg_ugkbfj4_DF8373C1DFDC4791A01A9766EC195F84&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F1144748728%3FselectedSellerId%3D101114559%26selectedOfferId%3DDF8373C1DFDC4791A01A9766EC195F84', // L
			'2065134182' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_590365262_2jvrf_rslunne_5BF0CBE273594021A028D2BBB99A6358&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F2065134182%3FselectedSellerId%3D101114559%26selectedOfferId%3D5BF0CBE273594021A028D2BBB99A6358', // XL
			'2400084369' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_590365262_b3b2k_oy602bj_B2AE915B4E60496280F8211D82EA8A30&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F2400084369%3FselectedSellerId%3D101114559%26selectedOfferId%3DB2AE915B4E60496280F8211D82EA8A30', // XXL
			'5116640957' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_590365262_un0bp_xwwas5m_A95285AFF0643C35B1C4A2BF91DC7FEC&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F5116640957%3FselectedSellerId%3D101114559%26selectedOfferId%3DA95285AFF0643C35B1C4A2BF91DC7FEC', // 3XL
			'11804120854' => 'https://goto.walmart.com/c/5610446/3914905/52554?veh=aff&sharedid=mp_101114559_590365262_19t9t_9m8rv21_D651161AB9DB37709507700819A82ACF&u=https%3A%2F%2Fwww.walmart.com%2Fip%2F11804120854%3FselectedSellerId%3D101114559%26selectedOfferId%3DD651161AB9DB37709507700819A82ACF', // 4XL
		),
	);
}
function knk_is_twc() {
	static $on = null;
	if ( null === $on ) {
		$path = isset( $_SERVER['REQUEST_URI'] ) ? (string) parse_url( $_SERVER['REQUEST_URI'], PHP_URL_PATH ) : '';
		$on = 'socks' === trim( $path, '/' );
	}
	return $on;
}
add_filter( 'request', function ( $qv ) {
	return knk_is_twc() ? array( 'page_id' => 109 ) : $qv;
} );
add_action( 'init', function () {
	// One address for the campaign page, so GA4 shows one row: /snowsocks-new/, www.knkcar.com/socks and /socks (no slash)
	// all go to https://knkcar.com/socks/ with their query string (utm tags). redirect_canonical is off for this page.
	$uri = isset( $_SERVER['REQUEST_URI'] ) ? (string) $_SERVER['REQUEST_URI'] : '';
	$path = (string) parse_url( $uri, PHP_URL_PATH );
	$slug = trim( $path, '/' );
	if ( 'snowsocks-new' !== $slug && 'socks' !== $slug ) return;
	$host = isset( $_SERVER['HTTP_HOST'] ) ? strtolower( (string) $_SERVER['HTTP_HOST'] ) : '';
	if ( 'socks' === $slug && '/socks/' === $path && $host === wp_parse_url( home_url(), PHP_URL_HOST ) ) return;
	$q = (string) parse_url( $uri, PHP_URL_QUERY );
	wp_redirect( home_url( '/socks/' ) . ( '' !== $q ? '?' . $q : '' ), 301 );
	exit;
} );
add_filter( 'redirect_canonical', function ( $url ) {
	return knk_is_twc() ? false : $url;
} );
add_action( 'template_redirect', function () {
	if ( ! knk_is_twc() || ! is_page( 109 ) ) return;
	header( 'X-Robots-Tag: noindex, nofollow', true );
	ob_start( 'knk_twc_swap_links' );
}, 0 );
add_action( 'wp_head', function () {
	if ( ! knk_is_twc() ) return;
	echo '<meta name="robots" content="noindex, nofollow">' . "\n";
}, 0 );
function knk_twc_swap_links( $html ) {
	$t = knk_twc_links();
	$put = function ( $found, $url ) { return false !== strpos( $found, '&amp;' ) ? str_replace( '&', '&amp;', $url ) : $url; };
	$html = preg_replace_callback( '~https://www\.amazon\.com/dp/([A-Z0-9]{10})[^"\'\s<>]*~', function ( $m ) use ( $t, $put ) {
		return isset( $t['amazon'][ $m[1] ] ) ? $put( $m[0], $t['amazon'][ $m[1] ] ) : $m[0];
	}, $html );
	$html = preg_replace_callback( '~https://goto\.walmart\.com/c/[^"\'\s<>]*?%2Fip%2F(\d+)[^"\'\s<>]*|https://www\.walmart\.com/ip/(\d+)[^"\'\s<>]*~', function ( $m ) use ( $t, $put ) {
		$id = '' !== $m[1] ? $m[1] : ( isset( $m[2] ) ? $m[2] : '' );
		return isset( $t['walmart'][ $id ] ) ? $put( $m[0], $t['walmart'][ $id ] ) : $m[0];
	}, $html );
	return preg_replace( '~(<a\b[^>]*\bhref=")https://knkcar\.com/snow-socks/(["#])~', '$1https://knkcar.com/socks/$2', $html );
}

/* 12. Google Analytics events for store clicks (owner, 2026-12-01, to measure the TWC campaign page): a click on any Amazon or
       Walmart link sends "click_amazon" or "click_walmart" with the size (when it comes from the size finder result), where
       on the page the link was, and the link. GA4 adds the page path itself, so /socks/ can be told apart. */
add_action( 'wp_footer', function () {
	?>
<script>
document.addEventListener('click', function (e) {
	var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
	if (!a || typeof window.gtag !== 'function') return;
	var store = /(^|\.)amazon\.com$/.test(a.hostname) ? 'amazon' : (/(^|\.)walmart\.com$/.test(a.hostname) ? 'walmart' : '');
	if (!store) return;
	var res = a.closest('.knk-sf__result'), size = res && res.querySelector('.knk-sf__size');
	window.gtag('event', 'click_' + store, {
		size: size ? size.textContent : '',
		placement: res ? 'size_finder' : (a.closest('.knk-fbuy') ? 'fixed_button' : 'page'),
		link_url: a.href
	});
}, true);
</script>
	<?php
}, 50 );

/* 13. Google Analytics: one property since 2026-12-05, G-RZG7ZRB6JH, created by the owner's manager and loaded by the Google
       Tag Manager container GTM-W5J98RLG in Divi's head code (Theme Options › Integration). The owner's own G-VYQPDB84DY,
       which this file used to add, was removed at the owner's request ("tek koda geçiyoruz"). The events in 5 and 12
       (size_finder, click_amazon, click_walmart) use the gtag() stub that the head code defines and reach the GTM Google tag. */
