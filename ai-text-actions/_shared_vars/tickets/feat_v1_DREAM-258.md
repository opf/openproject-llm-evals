**As** an any user  
**I want to** see primer toggle switch  
**so that** it&#39;s shown in chosen locale

**Acceptance criteria**

<img class="image_resized op-uc-image op-uc-image_inline" style="width:90px;" src="/api/v3/attachments/407018/content">

status string is using locale defined values.

**Technical notes**

Both values are hardcoded [here.](https://github.com/opf/primer_view_components/blob/main/app/components/primer/alpha/toggle_switch.html.erb#L7)

**Translation considerations**

*   Add two records to locale definitions as we don&#39;t have any. &#39;label\_switch.on&#39; and &#39;label\_switch.off&#39; or smth like that.
    
*   Pass locale via ToggleSwitch&#39;s initializer