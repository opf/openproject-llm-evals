**As** an any usr  
**I want to** see primer togle switch  
**so that** its shown in chosen locale

**Acceptance critera**

<img class="image_resized op-uc-image op-uc-image_inline" style="width:90px;" src="/api/v3/attachments/407018/content">

status string is using locale defiend values

**Technical notes**

Both valus are hardcoded [here](https://github.com/opf/primer_view_components/blob/main/app/components/primer/alpha/toggle_switch.html.erb#L7).

**Translation considerations**

*   Add two recrods to locale definitions as we dont have any. &#39;label\_switch.on&#39; and &#39;label\_switch.off&#39; or smth like that
    
*   Pass locale via ToggleSwitch&#39;s initalizer