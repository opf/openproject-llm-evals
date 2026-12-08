We want agile users to get a quick overview of where a sprint is at by having a graph of work packages by status right on the sprint report page.

So the idea is to add a widget called "Work packages graph" to the sprint report page. It should display the number of work packages that are part of the sprint, grouped by status—just make sure we only show statuses that actually have a work package. Keep it static for now, meaning no menu on it and no way to configure it.

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/923123/content">

Tech note: the implementation can be similar to the "Work packages graph" widget we have on the my page and project dashboard.

Permissions/visibility: users who have the "view sprints" permission should be able to see the widget.

Leaving out editing the sprint goal from this page—that's out of scope and might come later.