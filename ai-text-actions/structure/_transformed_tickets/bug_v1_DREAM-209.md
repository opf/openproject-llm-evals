Following up from https://community.openproject.org/meetings/4274#item-9469 — noticed something off when looking at the index page of a recurring meeting.

If you look at the headlines there, "Open" and "Planned" end up looking larger (or just more prominent) than the actual PageHeader, which feels backwards since the PageHeader should normally be the biggest thing on the page.

Here's what it looks like right now:

<img class="image_resized op-uc-image op-uc-image_inline" style="width:352px;" src="/api/v3/attachments/310099/content">

From the discussion in https://community.openproject.org/meetings/4274#item-9469, the plan to fix this at the Primer component level:
- Remove the `font-weight: 400` override in `PageHeader` so it keeps its default heavier weight
- Move that lower font-weight to the `heading` component instead for better overall balance

Example of how it should look:

<img class="image_resized op-uc-image op-uc-image_inline" style="width:646px;" src="/api/v3/attachments/310054/content">

Environment where this was spotted: OpenProject 15.3, Chrome on Mac OS X, German language.