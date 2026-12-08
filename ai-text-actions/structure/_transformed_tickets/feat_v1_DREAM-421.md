So for mobile devices (including Safari on iOS), we need to let project members pick a work package date using a mini calendar so they can actually see the weekday of the day they picked, plus tell whether it's a working day or a non-working day.

A big reason behind changing how this works is mobile Safari's odd behavior with date fields: if a date field is empty, Safari replaces it with today's date on focus, and with all the front-end logic in our date picker, that can inadvertently cause data changes or even data loss. To get around that, we'll switch to an input type of `text` instead, and actually just apply this updated date picker across *all* mobile devices—no more maintaining separate behavior just for Safari.

Here's what the mobile date picker needs to do:
- Put the Start and Finish date input fields on the same line, and hide Duration.
- Make those inputs `type="text"` instead of `date` (this avoids Safari's issue, avoids popping up a second date picker, and stops some browsers from showing a 'date' icon).
- Still allow focus on the fields so users can pick which date they're modifying, just suppress the OS keyboard. (Note: if we aren't able to suppress the OS keyboard effectively to avoid showing two different date pickers, we might have to disable the date fields completely—though that could make it hard to change *only* the finish date, for example.)
- Show a Flatpicker mini-calendar with just one month (not two like on desktop). This will be the *only* way users can enter dates; they won't be able to type them in anymore, similar to Google Flights as [Niels requested](https://community.openproject.org/projects/design-system/work_packages/66050/activity#comment-1390497).

You can check the [Mockups here](https://www.figma.com/design/HrWVktq0SsGI2dqqIKQ11M/Scheduling---Modes--Lag--Single-date?node-id=2103-9897).

If the viewport has room to display the full date picker:

<img class="image_resized op-uc-image op-uc-image_inline" style="width:353px;" src="/api/v3/attachments/748853/content">

If scrolling is needed:

<img class="image_resized op-uc-image op-uc-image_inline" style="width:349px;" src="/api/v3/attachments/748855/content">

No changes needed for permissions or visibility.