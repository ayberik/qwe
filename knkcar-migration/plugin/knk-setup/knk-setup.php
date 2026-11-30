<?php
/**
 * Plugin Name: K&K Migration Setup (temporary)
 * Description: One-time setup for the knkcar.com migration to Divi: marks Divi pages as builder pages, applies theme options. Safe to delete after activation.
 * Version: 1.0.0
 */
if ( ! defined( 'ABSPATH' ) ) exit;

function knk_setup_run() {
	$cfg = json_decode( file_get_contents( __DIR__ . '/config.json' ), true );
	$report = array( 'pages' => array(), 'options' => array() );

	// 1. Divi builder meta on every page that holds Divi 5 content.
	$pages = get_posts( array( 'post_type' => 'page', 'post_status' => array( 'publish', 'draft' ), 'numberposts' => -1 ) );
	foreach ( $pages as $p ) {
		if ( false === strpos( $p->post_content, 'wp:divi/placeholder' ) ) continue;
		update_post_meta( $p->ID, '_et_pb_use_builder', 'on' );
		update_post_meta( $p->ID, '_et_pb_page_layout', 'et_full_width_page' );
		update_post_meta( $p->ID, '_et_pb_show_title', 'off' );
		update_post_meta( $p->ID, '_et_pb_side_nav', 'off' );
		update_post_meta( $p->ID, '_et_pb_built_for_post_type', 'page' );
		$report['pages'][] = array( $p->ID, $p->post_name );
	}

	// 2. Divi theme options.
	$opts = get_option( 'et_divi', array() );
	if ( ! is_array( $opts ) ) $opts = array();
	foreach ( $cfg['et_divi'] as $k => $v ) { $opts[ $k ] = $v; }
	update_option( 'et_divi', $opts );
	$report['options'] = array_keys( $cfg['et_divi'] );

	// 3. Site CSS (Appearance > Customize > Additional CSS).
	$css = wp_update_custom_css_post( $cfg['css'], array( 'stylesheet' => 'Divi' ) );
	$report['css'] = is_wp_error( $css ) ? $css->get_error_message() : $css->ID;

	// 4. Elegant Themes product updates.
	if ( ! empty( $cfg['et_updates']['username'] ) ) {
		update_option( 'et_automatic_updates_options', array( 'username' => $cfg['et_updates']['username'], 'api_key' => $cfg['et_updates']['api_key'] ) );
		$report['et_updates'] = 'set';
	}

	// 5. Site identity + static front page.
	update_option( 'blogname', $cfg['blogname'] );
	update_option( 'blogdescription', $cfg['blogdescription'] );
	$home = get_page_by_path( 'home' );
	if ( $home ) { update_option( 'show_on_front', 'page' ); update_option( 'page_on_front', $home->ID ); $report['front'] = $home->ID; }
	if ( ! empty( $cfg['site_icon_id'] ) ) update_option( 'site_icon', (int) $cfg['site_icon_id'] );

	// 6. Clear Divi's generated CSS so pages are re-rendered with the new settings.
	if ( class_exists( 'ET_Core_PageResource' ) ) { ET_Core_PageResource::remove_static_resources( 'all', 'all' ); $report['cache'] = 'cleared'; }

	$report['time'] = current_time( 'mysql' );
	$up = wp_upload_dir();
	file_put_contents( trailingslashit( $up['basedir'] ) . 'knk-setup-report.json', wp_json_encode( $report ) );
	@unlink( __DIR__ . '/config.json' ); // do not leave the API key on disk
}
register_activation_hook( __FILE__, 'knk_setup_run' );
