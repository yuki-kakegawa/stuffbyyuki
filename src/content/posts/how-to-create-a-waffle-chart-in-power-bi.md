---
title: "How to Create a Waffle Chart in Power BI"
description: "Learn how to create a waffle chart in Power BI"
pubDate: 2023-01-06
updatedDate: 2023-01-09
category: "analytics"
tags: ["community", "data-visualization", "power-bi", "workout-wednesday"]
heroImage: "/images/posts/how-to-create-a-waffle-chart-in-power-bi/hero-Screen-Shot-2023-01-06-at-2.25.37-PM.png"
draft: false
---
## Waffle Chart in Power BI

An easy way to go about creating a waffle chart in Power BI is to use a custom visual. And that’s what I’ll be using to demonstrate in this blog. It looks like there is a way to do that without using a custom visual introduced in [this data-goblin’s website](https://data-goblins.com/power-bi/waffle) . 

Jsut FYI, I learned to use this custom visual because of one of the projects for [Workout-Wednesday Power BI](https://www.workout-wednesday.com/power-bi-challenges/). It’s one of the best resources honing your Power BI skills that I recommend to anybody 🙂

## Creating a Waffle Chart with a Custom Visual

I used [this custom visual](https://appsource.microsoft.com/en-us/product/power-bi-visuals/wa104381049?tab=overview) for the visualization. Please note that there is probably more custom visuals that can do that same.

* Firstly, you need to download the custom visual from the marketplace in power bi deskop. Click on the three dots and once a window pops up, type in “waffle chart”. And pick the one on the left, created by kiewic.com. 

![](/images/posts/how-to-create-a-waffle-chart-in-power-bi/image.png) ![](/images/posts/how-to-create-a-waffle-chart-in-power-bi/image-1.png)

* Confirm that the visual has been added to your visualization collection. Note that I already pinned the visual, so yours will appear right below the three dots. 

![](/images/posts/how-to-create-a-waffle-chart-in-power-bi/image-2.png)

* Then you click on the visual icon or drag and drop it onto the canvas just like you do when you create other visuals. And add fields that you want to see in the waffle chart. 

![](/images/posts/how-to-create-a-waffle-chart-in-power-bi/image-3.png)I use “Segment” and a measure “% Sales Grand Total” I created on this [dataset](https://data.world/rodyzakovich/workout-wednesday-2018-week-2)

Here’s the definition of my DAX measure:

```bash
% Sales Grand Total = 
VAR _Sales = [Total Sales]
VAR _AllInTheCurrentVisual =
CALCULATE (
    [Total Sales],
    ALLSELECTED ( Orders[Segment] )
)
VAR GrandTotalPercent = 
ROUND ( DIVIDE( _Sales, _AllInTheCurrentVisual ) * 100, 0 )

RETURN

GrandTotalPercent
``` 

That’s pretty much it! You can customize the figure used in the visual using [this website](https://kiewic.github.io/custom-shapes-in-the-power-bi-waffle-chart). That’s done by changing “Paths” parameter in the visual. 

![](/images/posts/how-to-create-a-waffle-chart-in-power-bi/image-4.png)

But other than that, no further modifications are needed! 

Here’s the final version of my visualization:

Power BI file you can download: [my github repo](https://github.com/yuki-kakegawa/PowerBI-Workout-Wednesday/tree/main/2021/week48)

## Conclusion

Hope you were able to follow my step by step instructions! This [workout-wednesday project](https://www.workout-wednesday.com/pbi-2021-w48/) also teaches you to create the same visual.
