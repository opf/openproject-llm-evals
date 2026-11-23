Currently, types cannot be deleted if they are active in any projects. This is correct if work packages are still in place (and we warn about them, allowing users to show the work packages and delete/edit them).

When the type is active in projects, but not actively in use, the deletion silently failed (the bug Sonita/Cécile saw). Rather than just adding an error flash message in this case, we want to inform users and let them confirm the deletion instead

**Acceptance criteria**

*   If a type is active in a project, but no work packages exists, and the user tries to delete them
    
*   A DangerDialog (no confirmation) is shown, listing the projects that will have the type removed.
    

<img class="image_resized op-uc-image op-uc-image_inline" style="width:358px;" src="/api/v3/attachments/924579/content">

<br>