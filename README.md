# Coffee Shop Domain Model

A Python object-oriented model representing a Coffee Shop with Customers, Coffees, and Orders.

## Features
- Full validation on all inputs with custom exceptions
- Many-to-many relationship between Customer ↔ Coffee via Order
- Aggregate methods: average price, number of orders
- Class method `Customer.most_aficionado(coffee)` returns the customer who spent the most on a given coffee

## Setup
```bash
pipenv install pytest
pipenv shell