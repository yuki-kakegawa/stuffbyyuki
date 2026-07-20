---
title: "Calculate the Max Sales Amount for Product"
description: "Setup I use the Contoso data model. You can access it dax.do or download pbix here. The data model looks like this: Code The result looks like this: Validating the output: Here’s the full code I used in dax.do: Explan..."
pubDate: 2023-03-02
category: "data-engineering"
tags: ["power-bi"]
heroImage: "/images/posts/calculate-the-max-sales-amount-for-product/hero-image.png"
draft: false
---
## Setup

I use the Contoso data model. You can access it [dax.do](https://dax.do/) or [download pbix here](https://www.microsoft.com/en-us/download/details.aspx?id=46801). 

The data model looks like this:

![](/images/posts/calculate-the-max-sales-amount-for-product/image-2.png)

## Code

```Bash MAXX ( VALUES ( 'Product'[ProductKey] ), [Sales Amount] ) ``` 

The result looks like this:

![](/images/posts/calculate-the-max-sales-amount-for-product/image.png)

Validating the output:

![](/images/posts/calculate-the-max-sales-amount-for-product/image-1.png)

Here’s the full code I used in dax.do:

```Bash DEFINE MEASURE Sales[Product Max Sales Amount] = MAXX ( VALUES ( 'Product'[ProductKey] ), [Sales Amount] ) EVALUATE ROW ( "Product Max Sales Amount", [Product Max Sales Amount] ) EVALUATE SUMMARIZECOLUMNS ( 'Product'[Product Name], "Sales", [Sales Amount] ) ORDER BY [Sales] DESC ``` 

## Explanation

VALUES() gets unique products from product table. You could just reference the table, but I use VALUES() to make sure I’m iterating unique values. I’ve seen cases where DAX engine was able to optimize better with VALUES() compared to without it.

MAXX() iterates each product and calculates the sum of sales, and take the max of those calculated sales values. If you’re used to SQL then it’s like creating a CTE that calculates the sum of sales at the product level and apply MAX over it. 

Also, it’s worth noting that context transition is in place where we have [Sales Amount].
