# Customer Orders Analysis

A self-contained Python project that demonstrates how lists, tuples,
dictionaries, sets, loops, conditionals, sorting, and a list comprehension can
be used to analyze e-commerce orders.

## Run

From this directory, run:

```powershell
python main.py
```

The script prints customer spending tiers, available categories, category
revenue, unique and frequently purchased products, top customers, cross-category
customer groups, and a short business-insights summary. It uses only the Python
standard library.

## Spending tiers

- **High-value buyer:** total spending is above $100
- **Moderate buyer:** total spending is $50 through $100, inclusive
- **Low-value buyer:** total spending is below $50

The sample orders are defined in `main.py`. Each order is stored as a tuple of
customer name, product, price, and category.
