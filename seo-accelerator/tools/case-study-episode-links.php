<?php
// Adds a link to the matching beLine podcast episode at the end of three case studies.
// Added Dec 14, 2026 by claude-seo at Brandon's request. Deactivate to remove it.
add_filter( 'the_content', function ( $content ) {
	if ( ! is_singular( 'case-studies' ) || ! in_the_loop() || ! is_main_query() ) {
		return $content;
	}
	$map = array(
		9937  => array( '/beline-podcast/kj-doors-rebranding-scaling-trades-business/', 'KJ Doors', 'Rebranding and Scaling a 40-Year Trades Business' ),
		11062 => array( '/beline-podcast/porter-family-exteriors-customer-lifetime-value/', 'Porter Family Exteriors', 'The Truth About Customer Lifetime Value' ),
		8322  => array( '/beline-podcast/kerri-raynor-scaling-trades-business/', 'Kerri Raynor of Raynor Services', 'The Hard Truth About Scaling a Trades Business' ),
	);
	$id = get_the_ID();
	if ( empty( $map[ $id ] ) || false !== strpos( $content, 'bem-episode-link' ) ) {
		return $content;
	}
	list( $url, $who, $title ) = $map[ $id ];
	$box = '<div class="bem-episode-link" style="box-sizing:border-box;width:calc(100% - 32px);max-width:1100px;margin:40px auto;padding:24px 28px;background:#161616;border-left:6px solid #febf3b;border-radius:8px">'
		. '<p style="margin:0 0 6px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#febf3b">On The beLine Podcast</p>'
		. '<p style="margin:0;font-size:20px;line-height:1.4;font-weight:700;color:#fff">' . esc_html( $who ) . ' joined us on the podcast. '
		. '<a href="' . esc_url( $url ) . '" style="color:#febf3b;text-decoration:underline">Watch &ldquo;' . esc_html( $title ) . '&rdquo; and read the takeaways</a>.</p></div>';
	return $content . $box;
}, 20 );
