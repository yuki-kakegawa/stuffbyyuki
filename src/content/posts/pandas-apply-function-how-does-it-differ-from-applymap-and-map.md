---
title: "Python Pandas .apply() function – how does it differ from .applymap() and .map()?"
description: "apply(), applymap(), and .map()"
pubDate: 2021-11-18
updatedDate: 2021-11-19
category: "data-engineering"
tags: ["python"]
heroImage: "/images/posts/pandas-apply-function-how-does-it-differ-from-applymap-and-map/hero-carbon-1.png"
draft: false
---
Pandas has a few functions that work very similarly, which are .apply(), .applymap(), and .map(). 

Here is a simple explanation:

> .map() and .applymap() are similar to .apply(), but .map() only works on Series and .applymap() only works on Dataframes. So I’d usually go ahead and use .apply() than these other two functions

I used .apply() for this small project as part of the on-going community project [Prepping data](https://preppindata.blogspot.com/). 

  * ![](/images/posts/pandas-apply-function-how-does-it-differ-from-applymap-and-map/carbon-1.png)

I’d probably prefer using .apply() in most cases since it covers both Series and Dataframes. 

Anyways, this was just a little introduction to .apply(), .applymap(), and .map() 🙂 Hope this helps! 

[Source code in my Github repo](https://github.com/StuffbyYuki/Prepping-Data/tree/main/2021/1)
