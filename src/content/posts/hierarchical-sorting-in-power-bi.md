---
title: "Hierarchical Sorting in Power BI"
description: "I explain how to sort values with hierarchies."
pubDate: 2021-05-26
updatedDate: 2021-06-15
category: "data-engineering"
tags: ["power-bi"]
heroImage: "/images/posts/hierarchical-sorting-in-power-bi/hero-image-14.png"
draft: false
---
I’m sure many people have used the sorting capability in Power BI, whether it be sorting by a column you’re using in the visual or sorting with the column tool (sort by another column). And they are super useful in many occasions! 

But there are also times where you want to sort values that have some hierarchy. How can you sort them in the way that the parent values are sorted ascending, but the child values are sorted descending? Things can get complicated pretty quickly but there is a solution! 

This is actually one of the problems I helped to solve at work. There are definitely other solutions but here is a solution I came up with.

Let’s say, you have this table containing product, type and value columns. This is what it looks like as is.

![](/images/posts/hierarchical-sorting-in-power-bi/image-13.png)

What if you wanted to modify this matrix visual so that the data is sorted alphabetically descending by product, and also by type as such that its order will be “Medium”, “Big”, and “Small”. There is no way to sort by multiple columns. So what’s the solution?

**A solution is to create an index for each column in the hierarchy.**

All you have to do is to add index columns to each of your parent and child categories so that each column in the hierarchy will be sorted as you want when sorting by another column in the column tools. You may need to be creative in adding your index column if you want your data to be dynamic. 

![](/images/posts/hierarchical-sorting-in-power-bi/image-14.png)Added index columns ![](/images/posts/hierarchical-sorting-in-power-bi/image-15.png)Sort by column for the parent hierarchy  ![](/images/posts/hierarchical-sorting-in-power-bi/image-16.png)Sort by column for the child hierarchy 

And you get…

![](/images/posts/hierarchical-sorting-in-power-bi/image-17.png)

We got it sorted as we wanted! Hope this post will help somebody in some way 😀

Download file here: [Link](https://github.com/StuffbyYuki/Yuki-s-Tech-Blog-Resources/tree/master/Hierarchical%20Sorting)
