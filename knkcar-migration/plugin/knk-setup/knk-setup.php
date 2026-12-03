<?php
/**
 * Plugin Name: K&K Migration Setup (temporary)
 * Description: One-time setup for the knkcar.com migration to Divi. Every step runs only when config.json asks for it. Safe to delete after activation.
 * Version: 2.2.0
 */
if ( ! defined( 'ABSPATH' ) ) exit;

function knk_setup_import_image( $path, $title ) {
	require_once ABSPATH . 'wp-admin/includes/image.php';
	$upload = wp_upload_bits( basename( $path ), null, file_get_contents( $path ) );
	if ( ! empty( $upload['error'] ) ) return $upload['error'];
	$id = wp_insert_attachment( array( 'post_title' => $title, 'post_mime_type' => wp_check_filetype( $upload['file'] )['type'], 'post_status' => 'inherit', 'guid' => $upload['url'] ), $upload['file'] );
	wp_update_attachment_metadata( $id, wp_generate_attachment_metadata( $id, $upload['file'] ) );
	return array( 'id' => $id, 'url' => $upload['url'] );
}

function knk_setup_run() {
	$file = __DIR__ . '/config.json';
	if ( ! file_exists( $file ) ) return;
	$cfg    = json_decode( file_get_contents( $file ), true );
	$report = array();

	// 1. Divi builder meta on every page that holds Divi 5 content.
	$report['pages'] = array();
	foreach ( get_posts( array( 'post_type' => 'page', 'post_status' => array( 'publish', 'draft' ), 'numberposts' => -1 ) ) as $p ) {
		if ( false === strpos( $p->post_content, 'wp:divi/placeholder' ) ) continue;
		update_post_meta( $p->ID, '_et_pb_use_builder', 'on' );
		update_post_meta( $p->ID, '_et_pb_page_layout', 'et_full_width_page' );
		update_post_meta( $p->ID, '_et_pb_show_title', 'off' );
		update_post_meta( $p->ID, '_et_pb_side_nav', 'off' );
		update_post_meta( $p->ID, '_et_pb_built_for_post_type', 'page' );
		$report['pages'][] = $p->ID;
	}

	// 2. Images shipped next to this file -> media library. Their URLs can be used below as {{img:key}}.
	$images = array();
	if ( ! empty( $cfg['import_images'] ) ) {
		foreach ( $cfg['import_images'] as $key => $img ) {
			$res = knk_setup_import_image( __DIR__ . '/' . $img['file'], $img['title'] );
			$images[ $key ] = $res;
		}
		$report['images'] = $images;
	}
	$subst = function ( $value ) use ( $images ) {
		$json = wp_json_encode( $value );
		foreach ( $images as $key => $img ) {
			if ( is_array( $img ) ) $json = str_replace( '{{img:' . $key . '}}', str_replace( '/', '\/', $img['url'] ), $json );
		}
		return json_decode( $json, true );
	};

	// 3. Divi theme options (merged into the existing et_divi array).
	if ( ! empty( $cfg['et_divi'] ) && is_array( $cfg['et_divi'] ) ) {
		$opts = get_option( 'et_divi', array() );
		if ( ! is_array( $opts ) ) $opts = array();
		foreach ( $subst( $cfg['et_divi'] ) as $k => $v ) { $opts[ $k ] = $v; }
		update_option( 'et_divi', $opts );
		$report['et_divi'] = array_keys( $cfg['et_divi'] );
	}

	// 4. Site CSS (Appearance > Customize > Additional CSS).
	if ( isset( $cfg['css'] ) && is_string( $cfg['css'] ) && '' !== $cfg['css'] ) {
		$css = wp_update_custom_css_post( $cfg['css'], array( 'stylesheet' => get_stylesheet() ) );
		$report['css'] = is_wp_error( $css ) ? $css->get_error_message() : $css->ID;
	}

	// 5. Generic options: arrays are merged into the stored value, scalars replace it.
	if ( ! empty( $cfg['options'] ) && is_array( $cfg['options'] ) ) {
		foreach ( $subst( $cfg['options'] ) as $name => $value ) {
			$current = get_option( $name, null );
			if ( is_array( $current ) && is_array( $value ) ) $value = array_replace_recursive( $current, $value );
			update_option( $name, $value );
			$report['options'][] = $name;
		}
	}

	// 6. All in One SEO settings through its own sanitize-and-save.
	if ( ! empty( $cfg['aioseo'] ) && function_exists( 'aioseo' ) ) {
		aioseo()->options->sanitizeAndSave( $subst( $cfg['aioseo'] ) );
		$o = aioseo()->options;
		$report['aioseo'] = array(
			'fb_default_source' => $o->social->facebook->general->defaultImageSourcePosts,
			'fb_default_image'  => $o->social->facebook->general->defaultImagePosts,
			'org_name'          => $o->searchAppearance->global->schema->organizationName,
			'org_logo'          => $o->searchAppearance->global->schema->organizationLogo,
			'facebook'          => $o->social->profiles->urls->facebookPageUrl,
			'author_archive'    => $o->searchAppearance->archives->author->show,
		);
	}

	// 7. Site icon (favicon).
	if ( ! empty( $cfg['site_icon_file'] ) && file_exists( __DIR__ . '/' . $cfg['site_icon_file'] ) ) {
		require_once ABSPATH . 'wp-admin/includes/image.php';
		require_once ABSPATH . 'wp-admin/includes/class-wp-site-icon.php';
		$upload = wp_upload_bits( 'knk-site-icon.png', null, file_get_contents( __DIR__ . '/' . $cfg['site_icon_file'] ) );
		if ( empty( $upload['error'] ) ) {
			$site_icon = new WP_Site_Icon();
			add_filter( 'intermediate_image_sizes_advanced', array( $site_icon, 'additional_sizes' ) );
			$attachment_id = wp_insert_attachment( array( 'post_title' => 'K&K site icon', 'post_mime_type' => 'image/png', 'post_status' => 'inherit', 'guid' => $upload['url'] ), $upload['file'] );
			update_post_meta( $attachment_id, '_wp_attachment_context', 'site-icon' );
			wp_update_attachment_metadata( $attachment_id, wp_generate_attachment_metadata( $attachment_id, $upload['file'] ) );
			update_option( 'site_icon', $attachment_id );
			$report['site_icon'] = $attachment_id;
		}
	}

	// 8. Clear Divi's generated CSS. The Hostinger deploy activates this plugin without loading the theme,
	// so Divi's classes are usually missing here; then the clear runs on the next normal request (below).
	if ( class_exists( 'ET_Core_PageResource' ) ) { ET_Core_PageResource::remove_static_resources( 'all', 'all' ); $report['cache'] = 'cleared'; }
	else { touch( __DIR__ . '/clear-divi-cache.flag' ); $report['cache'] = 'deferred to the next page request'; }

	$report['time'] = current_time( 'mysql' );
	$up = wp_upload_dir();
	file_put_contents( trailingslashit( $up['basedir'] ) . 'knk-setup-report.json', wp_json_encode( $report ) );
	@unlink( $file );
}
register_activation_hook( __FILE__, 'knk_setup_run' );

// Deferred step: clear Divi's generated CSS once the theme is loaded (see step 8). Without it, pages keep
// serving the old site CSS from Divi's cache after a CSS change. Result: uploads/knk-setup-cache.json.
add_action( 'wp_loaded', function () {
	$flag = __DIR__ . '/clear-divi-cache.flag';
	if ( ! file_exists( $flag ) ) return;
	@unlink( $flag );
	$cleared = class_exists( 'ET_Core_PageResource' );
	if ( $cleared ) ET_Core_PageResource::remove_static_resources( 'all', 'all' );
	$up = wp_upload_dir();
	file_put_contents( trailingslashit( $up['basedir'] ) . 'knk-setup-cache.json', wp_json_encode( array( 'cleared' => $cleared, 'time' => current_time( 'mysql' ) ) ) );
}, 99 );

// Deferred step: some deploy paths activate this plugin without loading the other plugins,
// so All in One SEO settings are applied on the next normal request from aioseo.json.
add_action( 'wp_loaded', function () {
	$file = __DIR__ . '/aioseo.json';
	if ( ! file_exists( $file ) || ! function_exists( 'aioseo' ) ) return;
	$items = json_decode( file_get_contents( $file ), true );
	@unlink( $file );
	if ( ! is_array( $items ) ) return;
	foreach ( $items as $item ) {
		$path = $item[0];
		$last = array_pop( $path );
		$obj  = aioseo()->options;
		foreach ( $path as $seg ) { $obj = $obj->{$seg}; }
		$obj->{$last} = $item[1];
	}
	aioseo()->options->save( true );
	$o = aioseo()->options;
	$report = array(
		'fb_source'      => $o->social->facebook->general->defaultImageSourcePosts,
		'fb_image'       => $o->social->facebook->general->defaultImagePosts,
		'tw_card'        => $o->social->twitter->general->defaultCardType,
		'org_name'       => $o->searchAppearance->global->schema->organizationName,
		'org_logo'       => $o->searchAppearance->global->schema->organizationLogo,
		'facebook'       => $o->social->profiles->urls->facebookPageUrl,
		'instagram'      => $o->social->profiles->urls->instagramUrl,
		'author_archive' => $o->searchAppearance->archives->author->show,
		'time'           => current_time( 'mysql' ),
	);
	$up = wp_upload_dir();
	file_put_contents( trailingslashit( $up['basedir'] ) . 'knk-setup-aioseo.json', wp_json_encode( $report ) );
}, 99 );
