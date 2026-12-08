<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/920586/content"> <img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/920646/content">

Okay, so thinking through how the cancel vs delete wording should work on both the overall meetings index and a series index page:

- For upcoming meetings, both the button and the dialog text should use "Cancel" — because once they're cancelled they're still visible in the planned section of a series, which means they can still be restored.
- For past meetings, we can't access or restore them after the action, so those should use "Delete" for the button and dialog text instead.
- One thing to keep in mind: ongoing meetings show up in both the upcoming and past tabs, and even when they're in the past tab they still need to use "Cancel".