# Agent pipelines

# Building a Reliable Agent Pipeline for WordPress‑Based Online‑Earning Content

I set up an agent pipeline that feeds evergreen content into a WordPress site used for automated online‑earning. The process is fully scripted, uses concrete tools, and can be reproduced months later without any date‑specific language.

## 1. Define a dedicated post type  
I create a custom post type called **Evergreen Post** via the `register_post_type` function in a small plugin. This isolates the content from regular blog entries and allows specific meta fields for scheduling and tracking.

## 2. Prepare the data payload  
Each article is compiled into a JSON payload that includes:

```json
{
  "title": "How to choose a niche for passive income",
  "content": "<p>Step‑by‑step guide ...</p>",
  "tags": ["passive income","niche selection"],
  "featured_image_url": "https://example.com/images/niche‑research.jpg",
  "publish_date": "2025-12-01 00:00:00"
}
```

The `publish_date` meta field holds a future timestamp; the pipeline never references the current moment.

## 3. Push data with the WordPress REST API  
I use the native REST endpoint `/wp/v2/evergreen-posts`. The request is authenticated with an Application Password generated in the WP user profile. A typical cURL command looks like:

```bash
curl -X POST https://mywebsite.com/wp-json/wp/v2/evergreen-posts \
     -H "Authorization: Basic <base64‑encoded‑username:application‑password>" \
     -H "Content-Type: application/json" \
     -d '{"title":"How to choose a niche for passive income","content":"<p>Step‑by‑step guide ...</p>","tags":["passive income","niche selection"],"featured_image_url":"https://example.com/images/niche‑research.jpg","publish_date":"2025-12-01 00:00:00"}'
```

## 4. Orchestrate the flow with Make (Integromat)  
I monitor a Google Sheet that receives a row for every article request. Each new row triggers a Make scenario that:

1. Calls the HTTP module to POST the payload to the WP REST API.  
2. Downloads the featured image from `featured_image_url` using the HTTP module.  
3. Uploads the image to the Media Library via the Media Upload endpoint, captures the `attachment_id`.  
4. Updates the post content to include `<figure><img src="https://mywebsite.com/wp-content/uploads/xxxx.jpg" alt="..." /></figure>`.

The scenario runs on a schedule that checks the sheet every 15 minutes, ensuring near‑real‑time ingestion without manual intervention.

## 5. Schedule automatic publishing  
After the POST request, the `publish_date` meta value is stored. A daily WP‑Cron job runs a custom PHP snippet that:

```php
function schedule_publish() {
    $posts = get_posts( array(
        'post_type'      => 'evergreen-post',
        'meta_key'       => 'publish_date',
        'meta_value'     => current_time('mysql'),
        'posts_per_page' => -1,
        'meta_query'     => array(
            array(
                'relation' => 'LESS_THAN',
                'type'     => 'DATE',
                'value'    => get_post_meta( $post->ID, 'publish_date', true ),
            ),
        ),
    ) );

    foreach ( $posts as $post_id ) {
        wp_update_post( array(
            'ID'           =>
