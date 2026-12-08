So Primer already has concepts written down and implemented in React for multi-level navigation with ActionMenus, and we want to get that working in our Rails implementation too. Here's the link to how they do it: https://primer-docs-preview.github.com/product/components/action-menu/#with-submenus

<img class="op-uc-image op-uc-image_inline" src="/api/v3/attachments/495518/content">

We should also make sure to follow their recommendations over at https://primer-docs-preview.github.com/product/components/action-menu/guideilnes/#multi-level.

Mainly, the ActionMenu needs to support nested sub menus, and those sub menu items have to support all the same things as first-level items:
- leading visuals
- dividers
- groups
- descriptions
- inactive items
- Multi-select (using a leading icon)

Also needs to be fully usable via keyboard:
- Pressing the "right" arrow key when focused on a menu item that has a sub-menu should expand the sub-menu and focus its first item (or the active item, if one exists).
- Pressing the "left" arrow key while focused on a sub-menu item should collapse it and return focus to the parent item it expanded from.
- Pressing "Enter" on a sub-menu item should *not* activate (i.e. click) it—instead, it should expand its sub-menu.
- "Up" and "Down" arrow keys should move focus to sibling items, keeping with the current `ActionMenu` behavior. Focus has to stay within the same menu only (so no transferring to items in parent or child sub-menus).
- Focus needs to "wrap" around: pressing "Down" on the last item goes to the first item, and pressing "Up" on the first item goes to the last item.
- Focusing items in the primary menu and sub-menus should only work via arrow keys. Tabbing should transfer focus out of the component entirely, just like the current `ActionMenu` behavior.

A potential place we'd use this is the "Create relations" dropdown.