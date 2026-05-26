from typing import List, Dict
import requests
import click
from rich.console import Console
from rich.table import Table

console = Console()

class BudgetTravelPlanner:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://tequila-api.kiwi.com/v2/search"

    def search_flights(self, departure: str, date: str, budget: float) -> List[Dict]:
        headers = {
            "apikey": self.api_key,
            "accept": "application/json",
        }
        params = {
            "fly_from": departure,
            "date_from": date,
            "date_to": date,
            "price_to": budget,
            "sort": "price",
            "limit": 10,
        }
        response = requests.get(self.base_url, headers=headers, params=params)
        response.raise_for_status()
        return response.json().get("data", [])

    def format_results(self, flights: List[Dict]) -> Table:
        table = Table(title="Affordable Destinations")
        table.add_column("Destination", style="cyan")
        table.add_column("Price", style="green")
        table.add_column("Airline", style="magenta")
        table.add_column("Departure", style="blue")

        for flight in flights:
            table.add_row(
                flight["cityTo"],
                f"${flight['price']}",
                flight["airlines"][0] if flight["airlines"] else "Unknown",
                flight["local_departure"].split("T")[0],
            )
        return table

@click.command()
@click.option("--departure", required=True, help="Departure city (e.g., 'New York')")
@click.option("--budget", required=True, type=float, help="Maximum budget for the flight")
@click.option("--date", required=True, help="Travel date (YYYY-MM-DD)")
@click.option("--api-key", default="", help="Kiwi.com API key (optional)")
def main(departure: str, budget: float, date: str, api_key: str):
    """Find affordable travel destinations based on your budget and travel dates."""
    if not api_key:
        console.print("[bold red]Error:[/bold red] Kiwi.com API key is required. Get one at https://tequila.kiwi.com/")
        return

    planner = BudgetTravelPlanner(api_key)
    flights = planner.search_flights(departure, date, budget)
    if not flights:
        console.print("[bold yellow]No flights found within your budget.[/bold yellow]")
        return

    table = planner.format_results(flights)
    console.print(table)

if __name__ == "__main__":
    main()