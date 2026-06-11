# Household Finance OS

Open-source decision tools for household liquidity, debt, investing, and life-cycle financial planning.

This project starts by upgrading the familiar "3-6 months of emergency savings" rule into a scenario-based household liquidity framework. The broader goal is to build a practical operating system for household financial decisions.

## Core Question

> How should a household design its cash and near-cash reserves across life stages, income risk, required debt payments, and market conditions?

The goal is not to hold more idle cash. The goal is to hold the right amount of liquidity in the right places.

## Why This Is Different

Most people already know the generic rule:

> Keep 3-6 months of expenses in cash.

That rule is simple, but it ignores the real drivers of household fragility:

- income volatility
- one-earner vs. two-earner household structure
- speed of income replacement after job loss
- mortgage, rent, car loan, student loan, and credit card obligations
- lifecycle stage
- expense flexibility
- opportunity cost of idle checking-account cash

This tool reframes emergency savings as the first module of a larger household finance operating system.

## Module 1: Household Liquidity Optimizer

The first module helps households decide how much conservative liquidity to hold, where to hold it, and when high-interest debt should take priority.

## What The Tool Does

The calculator asks for:

- monthly after-tax income
- essential living expenses
- mortgage or rent payment
- car loan payment
- student loan or other required loan payments
- credit card minimum payment and balance
- lifecycle stage
- income risk
- number of earners
- income replacement speed
- expense flexibility

It then produces:

- baseline, stress, and severe liquidity scenarios
- a target reserve for each scenario
- a simple account structure for implementation
- warnings when high-interest credit card debt may deserve priority over excess cash

## Liquidity Buckets

The suggested structure is intentionally simple for non-finance households:

1. Operating checking account  
   Keep about one month of bills here for immediate payments.

2. Insured high-yield savings or money market deposit account  
   Hold the next 1-2 months of obligations here.

3. Treasury-only money market fund or short Treasury bill ladder  
   Hold the extended reserve here when same-day access is not required.

This design aims to reduce idle cash drag while keeping emergency money conservative and accessible.

## Quick Start

Run:

```bash
python3 emergency_fund_calculator.py
```

Then answer the prompts.

## Example Use Case

A family with a mortgage, car payment, one main earner, low expense flexibility, and high income risk should not use the same liquidity rule as a debt-free two-earner household with flexible expenses.

The tool makes that difference visible.

## Easy Household Operating Rules

- Keep one month of required bills in checking.
- Put short-term reserves in an insured high-yield savings or money market deposit account.
- Put extended reserves in a conservative money market fund or short Treasury bill ladder only if liquidity timing is appropriate.
- Pay credit cards in full whenever possible.
- If credit card debt is revolving at a high interest rate, prioritize paying it down before holding large excess reserves.
- Recalculate after job changes, a new mortgage, a child, a major loan, or retirement.
- Do not invest emergency money in stocks or long-term bond funds.

## Important Product Distinctions

- A money market deposit account is a bank deposit product and may be FDIC-insured within applicable limits.
- A money market mutual fund is an investment product. It is generally low risk but is not FDIC-insured and can lose value.
- Treasury bills are backed by the U.S. government, but their market value can fluctuate before maturity.

## Project Roadmap

Household Finance OS can grow into a public library of decision tools:

- liquidity and emergency reserves
- credit card debt payoff priority
- mortgage vs. investing tradeoffs
- 401(k), Roth IRA, HSA, and 529 contribution priority maps
- insurance and risk-transfer checklists
- macro-to-household decision frameworks
- life-cycle financial planning case studies
- behavioral finance guardrails

## What This Project Demonstrates

This is not personalized financial advice. It is an educational decision tool that shows how personal finance can be more rigorous, dynamic, and context-aware.

## Disclaimer

This project is for education only. It is not investment, tax, legal, or individualized financial advice.
