# GoalOS ERD


```
users
 |
 +---- income_sources
 |
 +---- categories
 |          |
 |          +---- transactions
 |
 +---- budgets
 |
 +---- goals
 |          |
 |          +---- goal_contributions
 |
 +---- ai_insights
 |
 +---- financial_snapshots
```


## Design decision

The system separates:

1. Planned money

(budgets, goals)

2. Actual money

(transactions)


AI analyzes the difference.
