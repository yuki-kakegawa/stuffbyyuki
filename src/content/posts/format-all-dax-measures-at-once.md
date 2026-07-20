---
title: "Format All DAX Measures at Once"
description: "There are tools that help you format your DAX code such as Tabular Editor and daxformatter.com. They can only format your DAX one by one. Have you ever found yourself doing that before? Then this blog post is for you...."
pubDate: 2023-04-07
category: "data-engineering"
tags: ["power-bi"]
heroImage: "/images/posts/format-all-dax-measures-at-once/hero-image-1.png"
draft: false
---
There are tools that help you format your DAX code such as Tabular Editor and daxformatter.com. They can only format your DAX one by one. Have you ever found yourself doing that before? Then this blog post is for you. With C# scripting in Tabular Editor, you can format your DAX measures all at once! 

## Format All DAX Measures at Once with Tabular Editor

If you haven’t done any C# scripting in Tabular Editor, this can be a good introduction for you. There is a tab in Tabular Editor where you can write some C# code to do model operations. You can save your snippets so that you use can them not only in one report, but also in many others. 

1\. You switch to another tab called “C# Script”:

![](/images/posts/format-all-dax-measures-at-once/image.png)

2\. Copy and paste the following C# code:

```clike foreach (var m in Model.AllMeasures) { m.FormatDax(); } ``` 

![](/images/posts/format-all-dax-measures-at-once/image-1.png)

What the code is doing is to go through each measure and format it one by one. How simple is that! 

That’s pretty much it, but there is one thing you need to be careful when formatting DAX through C#. There are a few other ways to accomplish the same, but as [the documentation](https://docs.tabulareditor.com/te2/FormatDax.html) says, avoid writing the code like this:

![](/images/posts/format-all-dax-measures-at-once/Screen-Shot-2023-04-06-at-5.44.18-PM.png)

The followings are the alternatives to the deprecated version: 

  1. m.FormatDax();
  2. Model.AllMeasures.FormatDax();
  3. FormatDax(m);
  4. FormatDax(Model.AllMeasures);

These alternatives essentially batch all the FormatDAX() function calls into one request.

## Conclusion

With C# scripting in Tabular Editor, you can easily format all your DAX measures at once. You can do a lot more stuff with C# scripting, and that can definitely something can separate you from other Power BI developers. 

[Github repo](https://github.com/StuffbyYuki/TabularEditorScripts/tree/main/Format%20DAX)

[Tabular Editor documentatio](https://docs.tabulareditor.com/te2/FormatDax.html)[n](https://docs.tabulareditor.com/te2/FormatDax.html)
