# BudgetTravelPlanner

An open-source CLI tool to find affordable travel destinations based on your budget and travel dates.

## Features
- Enter your **budget**, **departure city**, and **travel dates**.
- Returns a list of **affordable destinations** with flight prices.
- Uses the [Kiwi.com Tequila API](https://tequila.kiwi.com/) for flight data.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/femirins/BudgetTravelPlanner.git
   cd BudgetTravelPlanner
   ```

2. Install dependencies:
   ```bash
   pip install -e .
   ```

3. Get a [Kiwi.com API key](https://tequila.kiwi.com/).

## Usage
```bash
budget_travel --departure "New York" --budget 500 --date 2026-12-25 --api-key YOUR_API_KEY
```

## Example Output
```
┏━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃ Destination            ┃ Price  ┃ Airline      ┃ Departure    ┃
┡━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━┩
│ Paris                  │ $299   │ Air France   │ 2026-12-25   │
│ Lisbon                 │ $349   │ TAP Air      │ 2026-12-25   │
└────────────────────────┴────────┴──────────────┴──────────────┘
```

## License
MIT