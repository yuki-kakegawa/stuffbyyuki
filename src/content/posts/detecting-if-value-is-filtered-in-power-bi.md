---
title: "Detecting If Value Is Filtered in Power BI"
description: "WoW 2021 Week18 – Power BI"
pubDate: 2021-06-02
updatedDate: 2021-07-28
category: "analytics"
tags: ["community", "power-bi", "workout-wednesday"]
heroImage: "/images/posts/detecting-if-value-is-filtered-in-power-bi/hero-viz-3.png"
draft: false
---
## WoW 2021 Week18 – Power BI

In this exercise, I implemented [ISFILTERED() function](https://docs.microsoft.com/en-us/dax/isfiltered-function-dax) in DAX. I was to create a simple game where the user selects pictures of either a cat or croissant, and they are to select only cats to win the game. 

I didn’t have a solution at first, but I eventually came up with a solution; use a slicer visual. 

My solution includes detecting if the image column is filtered or not, which involves ISFILTERED() function. I needed to create the whole logic with some numerical values as well. 

DAX makes it possible to implement what seems impossible at first!

The following DAX code is the only thing I needed to create for this game to work:

```
Status = 
var score = SUM( catorcroissantdata[iscat] )
var minValue = MIN( catorcroissantdata[iscat] )
var maxValue = MAX( catorcroissantdata[iscat] )

RETURN 

SWITCH( TRUE(),
    score = 4, "You Win!",
    minValue = -1 && ISFILTERED( catorcroissantdata[image] ), "You Lose...",
    //else
    "Keep Going!"
)
``` 

[Data Source](http://www.workout-wednesday.com/pbi-2021-w18/) | [Source Code](https://github.com/yuki-kakegawa/PowerBI-Workout-Wednesday/tree/main/2021/week18)
