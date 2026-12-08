Okay so right now, you can't delete a type if it's active in any projects. Which makes total sense if work packages are still in place—we warn about those and let users show the work packages so they can delete or edit them.

The thing is, when a type is active in projects but isn't actually in use, deleting it just silently failed (that's the bug Sonita/Cécile saw). Rather than just adding an error flash message for this, we want to inform users and let them confirm the deletion instead.

Basically what needs to happen:
- User tries to delete a type that's active in a project, but no work packages exist
- Pop up a DangerDialog (no confirmation), listing out the projects that will have the type removed.

<img class="image_resized op-uc-image op-uc-image_inline" style="width:358px;" src="/api/v3/attachments/924579/content">

<br>