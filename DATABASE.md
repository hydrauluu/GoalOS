# Database Design


## Main entities


User

Income Sources

Categories

Budget Plans

Transactions

Goals

Goal Contributions

AI Insights

Financial Snapshots



## Relations


User

has many:

- income sources
- budgets
- transactions
- goals
- insights



Goal

has many:

- contributions



Category

belongs to:

- user (custom category)
or
- system (default category)



Budget connects:

User + Category + Allocation rule
