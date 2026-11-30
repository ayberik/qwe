<?php
/**
 * Plugin Name: K&K site tweaks
 * Description: Adds K&K's postal address and contact point to the All in One SEO Organization schema, and a Content-Signal line to robots.txt. Source: knkcar-migration kit (GitHub ayberik/qwe).
 * Version: 1.0.0
 */
if ( ! defined( 'ABSPATH' ) ) exit;

/* Organization schema: postal address + customer-service contact (no phone, by owner's choice). */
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

/* robots.txt: say how content may be used (runs after All in One SEO, which builds robots.txt at priority 10000). */
add_filter( 'robots_txt', function ( $output ) {
	if ( false !== stripos( $output, 'Content-Signal' ) ) return $output;
	$line = 'Content-Signal: search=yes, ai-input=yes, ai-train=yes';
	$new  = preg_replace( '/^(User-agent:\s*\*\s*)$/mi', "$1\n" . $line, $output, 1, $count );
	return $count ? $new : "User-agent: *\n" . $line . "\n\n" . $output;
}, 10050 );
