If you create multiple CollapsibleSections below each other (technical) and collapse some, the spacing is off: there is no space under the open sections, but there is one below the closed ones. Looking at the component, the collapsed header is too large.

<img class="image_resized op-uc-image op-uc-image_inline" style="width:570px;" src="/api/v3/attachments/431756/content">

What we actually want is for the spacing to be the same everywhere, and a collapsed section should only be as high as the title.

<img class="image_resized op-uc-image op-uc-image_inline" style="width:577px;" src="/api/v3/attachments/431753/content">

Hint for QA: since we don't have this in production yet, this is hard to test, so it can be tested by going to https://qa.openproject-edge.com/lookbook/inspect/primer/open_project/collapsible_section/collapsed and inspecting via the browser dev tools.

Environment: OpenProject 16.0, Chrome, Mac OS X.