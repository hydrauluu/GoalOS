# Model Details


## User

id
telegram_id
username
currency
timezone


## IncomeSource

id
user_id
name
amount
frequency


## Category

id
user_id
name
type


Types:

expense
saving
investment
goal


## Transaction

id
user_id
category_id
amount
description
merchant
date
source
ai_confidence


## Budget

id
user_id
category_id
percentage
monthly_limit


## Goal

id
user_id
name
target_amount
current_amount
deadline
status


## GoalContribution

id
goal_id
amount
date


## AIInsight

id
user_id
type
content
created_at
