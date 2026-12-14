<?php
// Adds structured data (schema) to team, case study, service-area and podcast pages.
// Added Dec 14, 2026 by claude-seo at Brandon's request. Deactivate to remove it.
add_action( 'wp_head', function () {
	if ( ! is_singular() ) {
		return;
	}
	$id    = get_queried_object_id();
	$type  = get_post_type( $id );
	$url   = get_permalink( $id );
	$title = html_entity_decode( wp_strip_all_tags( get_the_title( $id ) ), ENT_QUOTES, 'UTF-8' );
	$org   = array( '@id' => 'https://bemarketing.com/#organization' );
	$node  = null;

	if ( 'team' === $type ) {
		$node = array( '@type' => 'Person', '@id' => $url . '#person', 'name' => $title, 'url' => $url, 'worksFor' => $org );
		$job  = trim( (string) get_post_meta( $id, 'job_type', true ) );
		if ( '' !== $job ) {
			$node['jobTitle'] = $job;
		}
		$img = get_the_post_thumbnail_url( $id, 'full' );
		if ( $img ) {
			$node['image'] = $img;
		}
	} elseif ( 'case-studies' === $type ) {
		$node = array(
			'@type'            => 'Article',
			'@id'              => $url . '#article',
			'headline'         => $title,
			'mainEntityOfPage' => $url,
			'datePublished'    => get_post_time( 'c', true, $id ),
			'dateModified'     => get_post_modified_time( 'c', true, $id ),
			'author'           => $org,
			'publisher'        => $org,
			'articleSection'   => 'Case studies',
		);
		$terms = get_the_terms( $id, 'vertical' );
		if ( is_array( $terms ) && $terms ) {
			$node['about'] = array_values( wp_list_pluck( $terms, 'name' ) );
		}
		$img = wp_get_attachment_image_url( (int) get_post_meta( $id, 'background', true ), 'full' );
		if ( ! $img ) {
			$img = get_the_post_thumbnail_url( $id, 'full' );
		}
		if ( $img ) {
			$node['image'] = $img;
		}
	} elseif ( 'location_page' === $type ) {
		if ( preg_match( '/\b(?:in|near)\s+([A-Z][A-Za-z .\x27-]+?)(?:,\s*([A-Z]{2}))?\s*$/i', $title, $m ) ) {
			$city = array( '@type' => 'City', 'name' => trim( $m[1] ) );
			if ( ! empty( $m[2] ) ) {
				$city['containedInPlace'] = array( '@type' => 'State', 'name' => strtoupper( $m[2] ) );
			}
			$node = array( '@type' => 'Service', '@id' => $url . '#service', 'name' => $title, 'serviceType' => 'Marketing services', 'provider' => $org, 'areaServed' => $city, 'url' => $url );
		}
	} elseif ( is_page( 'beline-podcast' ) ) {
		$node = array(
			'@type'       => 'PodcastSeries',
			'@id'         => $url . '#podcast',
			'name'        => 'The beLine Podcast',
			'url'         => $url,
			'description' => 'Conversations about entrepreneurship, marketing and the businesses behind the work, hosted by beMarketing.',
			'publisher'   => $org,
			'sameAs'      => array( 'https://www.youtube.com/playlist?list=PLBPTbPgkVGD_Kxu6liPPG7Sn6x1KgxxEs' ),
		);
	}

	if ( $node ) {
		$node = array_merge( array( '@context' => 'https://schema.org' ), $node );
		echo '<script type="application/ld+json" class="bem-schema">' . wp_json_encode( $node, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . '</script>' . "\n";
	}
}, 20 );
