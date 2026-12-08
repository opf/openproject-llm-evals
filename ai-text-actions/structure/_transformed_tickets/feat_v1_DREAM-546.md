I was trying to find an icon for a "Duplicate" option for Documents and ended up noticing a number of inconsistencies concerning these options:
- Copy URL to clipboard
- "Copy as one-time" (??)
- Duplicate

Here is what things currently look like:

Meeting:
<img class="image_resized op-uc-image op-uc-image_inline" style="width:301px;" src="/api/v3/attachments/814136/content">

Agenda item:
<img class="image_resized op-uc-image op-uc-image_inline" style="width:454px;" src="/api/v3/attachments/814138/content">

Work package:
<img class="image_resized op-uc-image op-uc-image_inline" style="width:320px;" src="/api/v3/attachments/814140/content">

Duplicate (for example):
<img class="image_resized op-uc-image op-uc-image_inline" style="width:384px;" src="/api/v3/attachments/814141/content">

Duplicate (work package):
<img class="image_resized op-uc-image op-uc-image_inline" style="width:419px;" src="/api/v3/attachments/814143/content">

What we need to do to sort this out:
- Use the `paste` icon for all 'Copy URL to clipboard' actions
- Rename 'copy' actions that lead to duplication to 'Duplicate' and use the `duplicate` icon
- For actual copy actions, use the existing `copy` icon
- Make sure to use these existing translation strings.