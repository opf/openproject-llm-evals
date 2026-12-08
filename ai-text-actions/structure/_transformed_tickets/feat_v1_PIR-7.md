Okay, so here are the thoughts on the template settings and wizard behavior for project attributes:

In the project initiation settings of a template, there needs to be a tab called "Project attributes". Inside it, we list all the project attributes that are active in that project, grouped by section. Each section should be a `BorderBox` component with the section name as the title and the attributes as individual rows. At the end of each attribute row, there's a toggleSwitch—when it's activated, that attribute will be part of the creation wizard. By default, all attributes should be set to "true", except for required CustomFields where the ToggleSwitch is disabled. In the section header, we also need options to enable or disable all attributes of that section at once. Also, if a project attribute gets disabled completely for the project, it should automatically vanish from the list in the project initiation settings on the next reload.

Then for the wizard itself: only attributes that are both active in the project and enabled for the wizard should be shown. If all attributes of a section are excluded, the whole section needs to be hidden from the wizard. Note that this setting is independent of the existing setting that decides whether the section is shown in the project overview sidebar or main section.

Mockups:

workPackageValue:68858:Mockups

<img class="image_resized op-uc-image op-uc-image_inline" style="width:534px;" src="/api/v3/attachments/832232/content">