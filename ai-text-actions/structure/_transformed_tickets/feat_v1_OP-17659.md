When filtering a hierarchy custom field, I need to still see the parent hierarchy levels so I actually know which sub item I'm selecting. Even if the parent levels don't match the search term, they should still be recognizable when filtering.

Right now, say you have a hierarchy like:
- Accounting -> Managers
- Sales -> Managers
- HR -> Managers
- ...

If I try to fill out that custom field on a work package and filter by "manag", this is what I get:

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/755675/content">

We actually have this exact issue on community.openproject.org too with the modules field. When searching for "auth":

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/755677/content">

I have no clue what the top-most "Authentication" belongs to.