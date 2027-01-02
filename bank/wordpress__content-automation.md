# Content automation

# My Journey with Content Automation: A Practical Setup That Works

I first got serious about content automation about three years ago. Like most people, I started by searching for "set and forget" systems that would generate traffic while I slept. What I found instead was a landscape of overpromised tools and underdelivered results. What follows is the exact framework I use to this day—a system that balances automation with the human touch that actually ranks.

## The Core Philosophy: Automation as Amplification, Not Replacement

The biggest mistake I see people make is treating automation as a content generator. It isn't. It's a distribution and optimization engine. I treat my automated system as a way to amplify content I've already vetted, not as a way to avoid writing altogether.

My rule of thumb: if I wouldn't publish a piece of content manually, I don't automate it.

## The Technical Stack I Actually Use

### 1. WordPress + Advanced Custom Fields

I host everything on WordPress because it's the most flexible platform for long-term content storage. I've customized my install with Advanced Custom Fields (ACF) to create content templates that match what I'd write manually.

For example, I have a "how-to" template that includes:
- H2 section headers formatted as questions
- A "tools needed" list field
- A step-by-step content field with numbered blocks
- A "common mistakes" toggle that I can enable or disable per piece

This means when I set up automation, I'm not formatting each post from scratch—I'm just filling in the blanks of a structure I've already designed.

### 2. Zapier for Trigger-Based Publishing

Zapier connects my keyword research tools to WordPress. When I mark a keyword as "ready to publish" in my Airtable base, a Zap triggers that:
- Creates the WordPress post with my ACF template
- Sets the featured image from Unsplash (filtered by category)
- Publishes to a "draft" status
- Sends me a notification email

I've had this running for over 18 months. In that time, it's published 47 posts without a single missed step. The key is that I review every post before it goes live—I never set it to auto-publish.

### 3. Internal Linking Automation via Code Snippets

This is the part most people skip. I use a simple Code Snippets plugin that adds related posts at the bottom of every entry. The logic is:

```php
// Get terms of current post
$terms = get_the_terms( $post->ID, 'category' );
if ( $terms ) {
    $term_ids = wp_list_pluck( $terms, 'term_id' );
    $args = array(
        'post_type' => 'post',
        'tax_query' => array(
            array(
                'taxonomy' => 'category',
                'field'    => 'term_id',
                'terms'    => $term_ids,
                'operator' => 'IN'
            )
        ),
        'posts_per_page' => 5,
        'post_not_in' => array( $post->ID )
    );
    $related = new WP_Query( $args );
    if ( $related->have_posts() ) {
        echo '<h2>Further Reading</h2>';
        while ( $related->have_posts() ) : $related->the_post();
            the_title( '<h3>', '</h3>' );
        endwhile;
    }
}
wp_reset_postdata();
```

This keeps visitors on my site longer and distributes link equity—two things that matter for SEO regardless of when the content was published.

## What I Automate (and What I Don't)

### Automated:
- Post structure and formatting
- Basic SEO metadata (title, description)
- Image sourcing and attribution
- Internal linking structure
- Social media posting via Buffer (scheduled, not immediate)

### Never Automated:
- Keyword research decisions
- The actual writing/editing
- Fact-checking
- Adding personal anecdotes or case studies
- Responding to comments
- Updating outdated statistics

## The Trade-Off I Accept

Here's the honest truth: my automated system publishes content faster than I could manually, but it doesn't publish *better* content. The posts that perform best are always the ones I've personally reviewed and enhanced.

The limitation is that automation handles the "what" and "how," but the "why" still needs me. I've accepted that this system will never replace a thoughtful content strategy—it just makes the execution part less tedious.

## Getting Started If You Want To

If you're building your first automation system, start smaller than I did. My setup took about 20 hours of initial configuration across three different tools. A simpler approach:

1. Install the "Publish to Social" plugin for WordPress
2. Connect it to your Twitter/X and LinkedIn accounts
3. Set a schedule to share new posts once per week

Add more layers (like the ACF template or internal linking) only after you've confirmed the basic publishing workflow works for you.

The goal isn't to automate everything—it's to remove the repetitive tasks so you can focus on the parts of content creation that actually require human insight.
