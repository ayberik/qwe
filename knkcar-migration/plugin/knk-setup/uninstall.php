<?php
if ( ! defined( 'WP_UNINSTALL_PLUGIN' ) ) exit;
$up = wp_upload_dir();
@unlink( trailingslashit( $up['basedir'] ) . 'knk-setup-report.json' );
@unlink( trailingslashit( $up['basedir'] ) . 'knk-setup-aioseo.json' );
@unlink( trailingslashit( $up['basedir'] ) . 'knk-setup-cache.json' );
