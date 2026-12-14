<?php
// Adds structured data (schema) to team, case study, service-area, contact and podcast pages, and video schema to the home and podcast pages.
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
	$extra = array();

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
		$named = array( 9423 => 'Colmar', 6958 => 'Valley Forge', 9076 => 'Gladwyne', 9074 => 'Elkins Park', 9071 => 'Skippack', 9070 => 'Horsham', 6751 => 'Oreland' );
		if ( isset( $named[ $id ] ) ) {
			$node = array( '@type' => 'Service', '@id' => $url . '#service', 'name' => $title, 'serviceType' => 'Marketing services', 'provider' => $org, 'areaServed' => array( '@type' => 'City', 'name' => $named[ $id ], 'containedInPlace' => array( '@type' => 'State', 'name' => 'PA' ) ), 'url' => $url );
		} elseif ( preg_match( '/\b(?:in|near)\s+([A-Z][A-Za-z .\x27-]+?)(?:,\s*([A-Z]{2}))?\s*$/i', $title, $m ) ) {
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
		// Latest three episodes, read from the YouTube playlist feed and kept for 12 hours.
		$eps = get_transient( 'bem_beline_episodes' );
		if ( false === $eps ) {
			$eps = array();
			$res = wp_remote_get( 'https://www.youtube.com/feeds/videos.xml?playlist_id=PLBPTbPgkVGD_Kxu6liPPG7Sn6x1KgxxEs', array( 'timeout' => 5 ) );
			if ( ! is_wp_error( $res ) && 200 === wp_remote_retrieve_response_code( $res ) && preg_match_all( '/<entry>(.*?)<\/entry>/s', wp_remote_retrieve_body( $res ), $entries ) ) {
				foreach ( $entries[1] as $e ) {
					if ( preg_match( '/<yt:videoId>([\w-]+)</', $e, $v ) && preg_match( '/<title>(.*?)<\/title>/s', $e, $t ) && preg_match( '/<published>([^<]+)</', $e, $p ) ) {
						$eps[] = array( 'id' => $v[1], 'name' => html_entity_decode( trim( $t[1] ), ENT_QUOTES, 'UTF-8' ), 'date' => trim( $p[1] ) );
					}
				}
				usort( $eps, function ( $a, $b ) { return strcmp( $b['date'], $a['date'] ); } );
				$eps = array_slice( $eps, 0, 3 );
			}
			set_transient( 'bem_beline_episodes', $eps, $eps ? 12 * HOUR_IN_SECONDS : 15 * MINUTE_IN_SECONDS );
		}
		foreach ( (array) $eps as $ep ) {
			$extra[] = array( '@context' => 'https://schema.org', '@type' => 'PodcastEpisode', 'name' => $ep['name'], 'url' => 'https://www.youtube.com/watch?v=' . $ep['id'], 'datePublished' => $ep['date'], 'partOfSeries' => array( '@id' => $url . '#podcast' ) );
		}
		// The two players the page embeds (newest beLine episode, newest full Hot Honey episode), from the page's own episode list.
		if ( function_exists( 'bemarketing_podcast_feed_v2' ) ) {
			foreach ( array( 'beline' => 'The beLine Podcast', 'hot_honey' => 'Hot Honey' ) as $series => $label ) {
				$res  = bemarketing_podcast_feed_v2( $series );
				$list = ( $res instanceof WP_REST_Response ) ? $res->get_data() : array();
				foreach ( (array) $list as $v ) {
					if ( ! empty( $v['clip'] ) ) {
						continue;
					}
					if ( ! empty( $v['id'] ) && ! empty( $v['title'] ) && ! empty( $v['published'] ) ) {
						$extra[] = array(
							'@context'     => 'https://schema.org',
							'@type'        => 'VideoObject',
							'name'         => html_entity_decode( $v['title'], ENT_QUOTES, 'UTF-8' ),
							'description'  => $label . ' from beMarketing: ' . html_entity_decode( $v['title'], ENT_QUOTES, 'UTF-8' ),
							'thumbnailUrl' => 'https://img.youtube.com/vi/' . $v['id'] . '/hqdefault.jpg',
							'uploadDate'   => $v['published'],
							'embedUrl'     => 'https://www.youtube.com/embed/' . $v['id'],
							'contentUrl'   => 'https://www.youtube.com/watch?v=' . $v['id'],
							'publisher'    => $org,
						);
					}
					break; // only the first full episode is embedded as a player
				}
			}
		}
	} elseif ( is_page( 'contact' ) ) {
		$node = array(
			'@type'     => array( 'Organization', 'ProfessionalService' ),
			'@id'       => 'https://bemarketing.com/#organization',
			'name'      => 'beMarketing',
			'url'       => 'https://bemarketing.com/',
			'telephone' => '+1-484-261-1149',
			'email'     => 'info@bemarketingsolutions.com',
			'address'   => array( '@type' => 'PostalAddress', 'streetAddress' => '1000 Germantown Pike, Suite G-2', 'addressLocality' => 'Plymouth Meeting', 'addressRegion' => 'PA', 'postalCode' => '19462', 'addressCountry' => 'US' ),
			'areaServed' => 'United States',
		);
	} elseif ( is_front_page() ) {
		// Hero film. Only output while that file is still the one on the page.
		$film = 'https://bemarketing.com/wp-content/uploads/2026/12/bem-v15-asset-68509830.mp4';
		if ( false !== strpos( str_replace( '\\/', '/', (string) get_post_meta( $id, '_elementor_data', true ) ), $film ) ) {
			$node = array(
				'@type'        => 'VideoObject',
				'@id'          => $url . '#hero-film',
				'name'         => 'beMarketing anniversary film montage',
				'description'  => 'Moving montage from the official beMarketing anniversary film.',
				'thumbnailUrl' => 'https://bemarketing.com/wp-content/uploads/2026/12/bem-v15-asset-dc42cb52.jpg',
				'uploadDate'   => '2026-12-08T12:14:14+00:00',
				'duration'     => 'PT10S',
				'contentUrl'   => $film,
				'publisher'    => $org,
			);
		}
	}

	if ( $node ) {
		$node = array_merge( array( '@context' => 'https://schema.org' ), $node );
		foreach ( array_merge( array( $node ), $extra ) as $n ) {
			echo '<script type="application/ld+json" class="bem-schema">' . wp_json_encode( $n, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE ) . '</script>' . "\n";
		}
	}
}, 20 );
