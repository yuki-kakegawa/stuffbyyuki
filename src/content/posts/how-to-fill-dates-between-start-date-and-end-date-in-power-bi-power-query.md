---
title: "How to Fill Dates Between Start Date and End Date in Power BI (Power Query)"
description: "A step by step guide to fill dates between start date and end date"
pubDate: 2021-05-26
updatedDate: 2021-06-15
category: "data-engineering"
tags: ["power-bi"]
heroImage: "/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/hero-image-11.png"
draft: false
---
The other day, I encountered a problem where I had my data and its shape looked like the following:

![](/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/image-6.png)

Essentially, what I wanted was to fill dates between start date and end date keeping the value the same. I’m sure there are so many other ways than how I solved this, but I wanted to do this in Power Query before getting data into a data model, so I’ve done this in M language (MDX). 

The solution itself shouldn’t be hard to understand or implement to both who are proficient in M and who are pretty much beginners in it. In this post, I’ll go through the process step by step so anyone can understand how I did it.

* * *

First you load the data, and it’ll look something like this:

![](/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/image-7.png)

And then you’ll go to “Add Column” tab, and choose “Custom Column”.

![](/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/image-8.png)

You see a pop up window as you have clicked that. And finally, you change the new column name to whatever you want and add the following code into the formula area:

``` { Number.From([StartDate])..Number.From([EndDate]) } ``` ![](/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/image-3.png)

What this code is doing is to convert StartDate and EndDate to numbers so that we can get them put into a list of numbers. 

After you’ve done that step, you should see the following; a new column called Date has been added that you can expand since it contains a list of values.

![](/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/image-9.png)

You click on the right top corner in the Date column, and choose “Expand to New Rows”.

![](/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/image-10.png)

Now that the date column is expanded vertically, you can change its date type from number to Date. 

![](/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/image-11.png) ![](/images/posts/how-to-fill-dates-between-start-date-and-end-date-in-power-bi-power-query/image-12.png)

* * *

Done! You can go ahead and remove other columns as needed. We’ve successfully filled dates between StartDate and EndDate. M language comes in handy for data transformation and manipulation.

Feel free to download files here: [Fill Dates Between Dates](https://github.com/StuffbyYuki/Yuki-s-Tech-Blog-Resources/tree/master/Fill%20Dates%20Between%20Dates%20in%20MDX)
