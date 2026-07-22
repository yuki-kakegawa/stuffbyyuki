---
title: "How to Add Custom Functionality in Polars"
description: "Polars being one of the best Python libraries to work with data, it’s still new and it lacks some functionalities you may find in pandas, for example. But did you know there is a way to add your own custom functionali..."
pubDate: 2023-05-19
category: "data-engineering"
tags: ["python"]
heroImage: "/images/posts/how-to-add-custom-functionality-in-polars/hero-carbon3.png"
draft: false
---
Polars being one of the best Python libraries to work with data, it’s still new and it lacks some functionalities you may find in pandas, for example. 

But did you know there is a way to add your own custom functionality/method to Polars without having to go through the process and complexity of contributing to the codebase? 

You can basically “register” your custom functionality to Polars’ namespace ([expression](https://pola-rs.github.io/polars/py-polars/html/reference/api/polars.api.register_expr_namespace.html#polars.api.register_expr_namespace), [dataframe](https://pola-rs.github.io/polars/py-polars/html/reference/api/polars.api.register_dataframe_namespace.html#polars.api.register_dataframe_namespace), [lazyframe](https://pola-rs.github.io/polars/py-polars/html/reference/api/polars.api.register_lazyframe_namespace.html#polars.api.register_lazyframe_namespace), and [series](https://pola-rs.github.io/polars/py-polars/html/reference/api/polars.api.register_series_namespace.html#polars.api.register_series_namespace)). 

If you want to follow along, here’s the link to the [Github repo](https://github.com/StuffbyYuki/Python-Polars-Tips-and-Tricks/tree/main/add_custom_functionality).

## 2 Ways to Extend the Polars API

Technically there is one way of registering your functionality to Polars’ namespace, but you can do it in two different ways. 

One way is to use the decorator explained in [Polars’ website](https://pola-rs.github.io/polars/py-polars/html/reference/api.html). For my use case, I’m adding a custom expression to title case string values. 

```python
import polars as pl

#define and register your custom functionality
@pl.api.register_expr_namespace('custom')
class CustomStringMethodsCollection:
    def __init__(self, expr: pl.Expr):
        self._expr = expr

    def to_title_case(self) -> pl.Expr:
        convert_to_title = (
            pl.element().str.slice(0, 1).str.to_uppercase() 
            + 
            pl.element().str.slice(1).str.to_lowercase()
            )
        
        converted_elements = (
            self._expr
            .str.split(' ')
            .arr.eval(convert_to_title)
            .arr.join(separator=' ')
            )
        return converted_elements

# see if this works
df = pl.LazyFrame(
    {'Name': ['mike mikEMiKe', 'SaRaH SarAhSarah MIKe', 'your name']}
)

print(
    df.with_columns(
        pl.col('Name').custom.to_title_case()
    )
    .collect()
)
'''
output:
shape: (3, 1)
┌───────────────────────┐
│ Name                  │
│ ---                   │
│ str                   │
╞═══════════════════════╡
│ Mike Mikemike         │
│ Sarah Sarahsarah Mike │
│ Your Name             │
└───────────────────────┘
'''
``` 

What you’d probably do in practice is to create a dedicated file to store custom expressions and reference them into your code. You can refer to [this post ](/write-better-code-with-pipe-in-polars/)on how I’m doing that.

Another way is to your custom method to the base class, explained in [this thread in stack overflow](https://stackoverflow.com/questions/75309486/how-to-extend-polars-api-without-creating-a-namespace)

```python
import polars as pl

def to_title_case(self) -> pl.Expr:
        convert_to_title = (
            pl.element().str.slice(0, 1).str.to_uppercase() 
            + 
            pl.element().str.slice(1).str.to_lowercase()
            )
        
        converted_elements = (
            self
            .str.split(' ')
            .arr.eval(convert_to_title)
            .arr.join(separator=' ')
            )
        return converted_elements

pl.Expr.to_title_case = to_title_case

df = pl.LazyFrame(
    {'Name': ['mike mikEMiKe', 'SaRaH SarAhSarah MIKe', 'your name']}
)

print(
    df.with_columns(
        pl.col('Name').to_title_case()
    )
    .collect()
)
'''
output:
┌───────────────────────┐
│ Name                  │
│ ---                   │
│ str                   │
╞═══════════════════════╡
│ Mike Mikemike         │
│ Sarah Sarahsarah Mike │
│ Your Name             │
└───────────────────────┘
'''
``` 

You’re adding a custom method directly to the base class. The first approach is probably better especially when you have multiple custom functionalities you’re trying to implement. 

## Summary

Being able to add your own custom functionality enriches Polars’ potential even more. Polars is trying to catch up to a framework like pandas in terms of the number operations or things you can do. Until then, we just create what we need if that doesn’t yet exist in Polars 🙂

[Github repo](https://github.com/StuffbyYuki/Python-Polars-Tips-and-Tricks/tree/main/add_custom_functionality)

## References

* https://pola-rs.github.io/polars/py-polars/html/reference/api.html
* https://stackoverflow.com/questions/75309486/how-to-extend-polars-api-without-creating-a-namespace
