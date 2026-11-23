This is following [https://community.openproject.org/meetings/4274#item-9469](https://community.openproject.org/meetings/4274#item-9469)

### Steps to reproduce

1.  Go to the index page of a recurring meeting
    
2.  Observe the headlines on the page
    

### What is the buggy behavior?

*   The headlines &quot;Open&quot; &nbsp;and &quot;Planned&quot; are perceived larger (or more important) than the actual PageHeader
    
*   Usually, the PageHeader should be the largest element on the page
    

<img class="image_resized op-uc-image op-uc-image_inline" style="width:352px;" src="/api/v3/attachments/310099/content">

### What is the expected behavior?

_Taken from_  [_https://community.openproject.org/meetings/4274#item-9469_](https://community.openproject.org/meetings/4274#item-9469)

1.  Remove `font-weight: 400` override in PageHeader (so that it&#39;s a heavier weight, as is default in PageHeader).
    
    1.  We will then apply this lower font-weight to the `heading` component. Better balance overall
        
2.  This modification will be done at a Primer component level.
    
3.  Screenshot for example:
    

<br>

<img class="image_resized op-uc-image op-uc-image_inline" style="width:646px;" src="/api/v3/attachments/310054/content">

###   

### Environment information

**OpenProject version**

_15.3_

**Browser**

*   [x] Chrome
*   [ ] Firefox
*   [ ] Safari
*   [ ] Mobile Safari
*   [ ] Other (please specify)

**Operating System**

*   [ ] Windows
*   [x] Mac OS X
*   [ ] Mobile iOS
*   [ ] Mobile Android
*   [ ] Linux (please specify distro)
*   [ ] Chrome OS
*   [ ] Other (please specify)

**Language**

_German_