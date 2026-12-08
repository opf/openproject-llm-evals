Speaking as a core user and project manager, the speed when jumping between Wiki pages really needs to be faster for a good editing and user experience. Right now, even though my OpenProject server is on a 1000MB LAN, clicking a sub wiki link in the left navigation bar takes almost 0.6s for a page refresh—probably because of the Angular framework. Meanwhile, links on wikipedia.org entries over the internet take less than 0.2s.

A couple of thoughts on how this should work:
- Put the wiki jump links in the right content area instead of the left navigation bar. A simple HTML-type link might be faster without the effect of the navigation bar.
- If an entry item is long, having the jump link in the right-side area means it will show all the words.

Here's what it looks like right now in OpenProject vs. Wikipedia:

[Image: Wiki page in OpenProject]

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/81537/content">

[Image: juml link in wikipedia.org]

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/81538/content">