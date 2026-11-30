<?php
/**
 * Plugin Name: K&K Migration Setup (temporary)
 * Description: One-time setup for the knkcar.com migration to Divi. Every step runs only when config.json asks for it. Safe to delete after activation.
 * Version: 2.0.0
 */
if ( ! defined( 'ABSPATH' ) ) exit;

function knk_setup_run() {
	$file = __DIR__ . '/config.json';
	if ( ! file_exists( $file ) ) return;
	$cfg    = json_decode( file_get_contents( $file ), true );
	$report = array();

	// 1. Divi builder meta on every page that holds Divi 5 content.
	$report['pages'] = array();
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

	// 2. Divi theme options (merged into the existing et_divi array).
	if ( ! empty( $cfg['et_divi'] ) && is_array( $cfg['et_divi'] ) ) {
		$opts = get_option( 'et_divi', array() );
		if ( ! is_array( $opts ) ) $opts = array();
		foreach ( $cfg['et_divi'] as $k => $v ) { $opts[ $k ] = $v; }
		update_option( 'et_divi', $opts );
		$report['et_divi'] = array_keys( $cfg['et_divi'] );
	}

	// 3. Site CSS (Appearance > Customize > Additional CSS).
	if ( isset( $cfg['css'] ) && is_string( $cfg['css'] ) && '' !== $cfg['css'] ) {
		$css = wp_update_custom_css_post( $cfg['css'], array( 'stylesheet' => get_stylesheet() ) );
		$report['css'] = is_wp_error( $css ) ? $css->get_error_message() : $css->ID;
	}

	// 4. Elegant Themes product updates.
	if ( ! empty( $cfg['et_updates']['username'] ) ) {
		update_option( 'et_automatic_updates_options', array( 'username' => $cfg['et_updates']['username'], 'api_key' => $cfg['et_updates']['api_key'] ) );
		$report['et_updates'] = 'set';
	}

	// 5. Site identity + static front page.
	if ( ! empty( $cfg['blogname'] ) ) update_option( 'blogname', $cfg['blogname'] );
	if ( ! empty( $cfg['blogdescription'] ) ) update_option( 'blogdescription', $cfg['blogdescription'] );
	if ( ! empty( $cfg['front_page_slug'] ) ) {
		$home = get_page_by_path( $cfg['front_page_slug'] );
		if ( $home ) { update_option( 'show_on_front', 'page' ); update_option( 'page_on_front', $home->ID ); $report['front'] = $home->ID; }
	}

	// 6. Generic options: arrays are merged into the stored value, scalars replace it.
	if ( ! empty( $cfg['options'] ) && is_array( $cfg['options'] ) ) {
		foreach ( $cfg['options'] as $name => $value ) {
			$current = get_option( $name, null );
			if ( is_array( $current ) && is_array( $value ) ) $value = array_replace_recursive( $current, $value );
			update_option( $name, $value );
			$report['options'][] = $name;
		}
	}

	// 7. Site icon (favicon) from a PNG shipped next to this file.
	if ( ! empty( $cfg['site_icon_file'] ) && file_exists( __DIR__ . '/' . $cfg['site_icon_file'] ) ) {
		require_once ABSPATH . 'wp-admin/includes/image.php';
		require_once ABSPATH . 'wp-admin/includes/class-wp-site-icon.php';
		$upload = wp_upload_bits( 'knk-site-icon.png', null, file_get_contents( __DIR__ . '/' . $cfg['site_icon_file'] ) );
		if ( empty( $upload['error'] ) ) {
			$site_icon = new WP_Site_Icon();
			add_filter( 'intermediate_image_sizes_advanced', array( $site_icon, 'additional_sizes' ) );
			$attachment_id = wp_insert_attachment( array(
				'post_title'     => 'K&K site icon',
				'post_mime_type' => 'image/png',
				'post_status'    => 'inherit',
				'guid'           => $upload['url'],
			), $upload['file'] );
			update_post_meta( $attachment_id, '_wp_attachment_context', 'site-icon' );
			wp_update_attachment_metadata( $attachment_id, wp_generate_attachment_metadata( $attachment_id, $upload['file'] ) );
			update_option( 'site_icon', $attachment_id );
			$report['site_icon'] = $attachment_id;
		} else {
			$report['site_icon'] = $upload['error'];
		}
	}

	// 8. Clear Divi's generated CSS so pages are re-rendered with the new settings.
	if ( class_exists( 'ET_Core_PageResource' ) ) { ET_Core_PageResource::remove_static_resources( 'all', 'all' ); $report['cache'] = 'cleared'; }

	$report['time'] = current_time( 'mysql' );
	$up = wp_upload_dir();
	file_put_contents( trailingslashit( $up['basedir'] ) . 'knk-setup-report.json', wp_json_encode( $report ) );
	@unlink( $file ); // never leave the config (it may hold keys) on disk
}
register_activation_hook( __FILE__, 'knk_setup_run' );
