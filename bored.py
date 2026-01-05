import requests

API_URL = "https://restcountries.com/v3.1/all"

def fetch_countries():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.ConnectionError:
        print("Error: No internet connection.")
        return None

    except requests.exceptions.HTTPError:
        print("Error: API request failed.")
        return None

    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
        return None


def get_user_input():
    try:
        region = input("Enter a region (Africa, Americas, Asia, Europe, Oceania): ").strip().lower()
        min_population = int(input("Enter minimum population: "))
        return region, min_population

    except ValueError:
        print("Error: Please enter a valid number for population.")
        return None, None


def process_countries(countries, region, min_population):
    filtered = []

    for country in countries:
        country_region = country.get("region", "").lower()
        population = country.get("population", 0)

        if country_region == region and population >= min_population:
            name = country.get("name", {}).get("common", "Unknown")
            capital = country.get("capital", ["N/A"])[0]

            filtered.append({
                "name": name,
                "capital": capital,
                "population": population
            })

    # Sort countries by population (descending)
    filtered.sort(key=lambda x: x["population"], reverse=True)

    return filtered


def display_results(countries):
    if not countries:
        print("\nNo countries found with the given criteria.")
        return

    print("\n Matching Countries:")
    print("-" * 50)

    for country in countries[:5]:
        print(f"Country    : {country['name']}")
        print(f"Capital    : {country['capital']}")
        print(f"Population : {country['population']:,}")
        print("-" * 50)


def main():
    print("Welcome to Country Info Explorer\n")

    countries = fetch_countries()
    if countries is None:
        return

    region, min_population = get_user_input()
    if region is None:
        return

    result = process_countries(countries, region, min_population)
    display_results(result)


if __name__ == "__main__":
    main()
