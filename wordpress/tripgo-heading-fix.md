# Tripgo / WordPress Heading Fix — Selector-to-Template Patch Map

**Status:** Ready to apply once the HPTT Tripgo child-theme files or WP access are available.
**Verified against:** live `/tour/shimla-tour-package-from-delhi/` HTML on 2026-11-25.

## 1. Locate the source templates

Run these inside `wp-content/`:

```bash
rg -n "ova-features-product" themes plugins
rg -n "related-title" themes plugins
rg -n "ova-product-title" themes plugins
rg -n "querySelectorAll\('h2\.ova-product-title'" themes plugins
```

Do not edit the parent Tripgo theme or the Ovatheme plugin directly. Copy the relevant template into the active child theme, preserving its WooCommerce/template path.

## 2. Required semantic changes

| Live selector / source | Current | Target | Notes |
|---|---|---|---|
| `.ova-features-product .title-desc h6.title` | `<h6 class="title">Duration</h6>` | `<span class="title">Duration</span>` or `<dt>Duration</dt>` | Quick facts are labels, not document sections |
| Price heading inside tour content | H4/H6 | H2 | Content-level fix; use “Price & Package Options” |
| `.content-product-item h2.heading-tour-plan` | H2 “Tour itinerary Plan” | H2 “Detailed Itinerary” | Keep H2; rename for clarity |
| `.single-product-related h3.related-title` | H3 “Other Tours You May Like” | H2 | Parent section for related cards |
| `.single-product-related h2.ova-product-title` | H2 product titles | H3 | Child cards under the related H2 |
| Archive product cards `.ova-product-title` | H2 | H3 when an H2 grid heading exists | Add H2 “Choose Your …” before the grid |
| Footer Elementor headings | H4 | H2 or non-heading label | Never skip from content H2 to footer H4 |
| `/itinerary/` archive | no H1 | H1 `the_archive_title()` | One archive H1; post titles H2 |
| Itinerary single | H1 + duplicate H2 title | H1 only | Remove duplicate body title heading |

## 3. Safe markup patterns

### Quick facts
```php
<div class="title-desc">
  <span class="title"><?php esc_html_e( 'Duration', 'tripgo' ); ?></span>
  <p class="desc"><?php echo esc_html( $duration ); ?></p>
</div>
```

If the template can be restructured:
```html
<dl class="ova-features-product">
  <div class="feature">
    <dt>Duration</dt><dd>3 Nights / 4 Days</dd>
  </div>
</dl>
```

Update any CSS selector that explicitly targets `h6.title` to target `.title` or `dt`.

### Related section
```php
<h2 class="related-title"><?php esc_html_e( 'Other Tours You May Like', 'tripgo' ); ?></h2>
```

### Product-card heading (context-aware)
```php
$hptt_heading_tag = ( is_single() || is_product_category() ) ? 'h3' : 'h2';
printf(
    '<%1$s class="ova-product-title"><a href="%2$s">%3$s</a></%1$s>',
    esc_attr( $hptt_heading_tag ),
    esc_url( get_permalink() ),
    esc_html( get_the_title() )
);
```

Use this only in the shared product-card template. The main single-product title remains H1.

### Archive H1
```php
<h1 class="archive-title"><?php the_archive_title(); ?></h1>
```

## 4. Remove the JavaScript workaround

The live page currently contains:

```js
document.querySelectorAll('h2.ova-product-title').forEach(function(h2){
  // creates a span and replaces the H2
});
```

Remove it after the server-rendered headings are corrected. It masks the source hierarchy, creates a flash of incorrect semantics and does not help screen readers reliably.

## 5. Conversion-first section order

```text
H1
quick facts + price/CTA
H2 Overview
H2 Price & Hotel Categories
H2 Places Covered
H2 How to Reach
H2 Detailed Itinerary
H2 Inclusions & Exclusions
H2 Best Time
H2 Booking / Child / Cancellation Policy
H2 Why Book with HPTT
H2 FAQs
H2 Guest Reviews
H2 Other Tours You May Like
```

Add section IDs and a sticky jump nav:
`Overview · Price · Places · How to reach · Itinerary · Inclusions · FAQs · Reviews`.

## 6. QA after patch

```bash
python3 scripts/qa_html.py publish
```

Then inspect the rendered browser accessibility outline (not just view-source):
- one H1
- no H1 → H6 jump
- no H3 “Other Tours” followed by H2 cards
- no footer H2 → H4 jump
- itinerary archive has one H1

Finally run Lighthouse and Google Rich Results Test on one product, one category and one itinerary article before rolling out site-wide.
