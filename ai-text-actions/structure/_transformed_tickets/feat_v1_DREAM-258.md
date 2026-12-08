We need to make sure any user sees the primer toggle switch in their chosen locale instead of hardcoded strings.

<img class="image_resized op-uc-image op-uc-image_inline" style="width:90px;" src="/api/v3/attachments/407018/content">

Right now, both values for the status string are hardcoded [here](https://github.com/opf/primer_view_components/blob/main/app/components/primer/alpha/toggle_switch.html.erb#L7) instead of using locale-defined values.

To fix this for translations:
- We don't have any locale definitions for this yet, so add two records like `'label_switch.on'` and `'label_switch.off'` or smth like that.
- Pass the locale via `ToggleSwitch`'s initializer so the status string pulls from those locale values.