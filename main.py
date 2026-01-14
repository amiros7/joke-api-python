import requests


def get_random_joke():
    """Get a random joke from any category"""
    url = "https://v2.jokeapi.dev/joke/Any"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            # Check if there's an error in the response
            if data.get('error'):
                print(f"Error: {data.get('message', 'Unknown error')}")
                return

            # JokeAPI has two types of jokes: single and twopart
            if data['type'] == 'single':
                print(f"Joke: {data['joke']}")
            else:  # twopart
                print(f"Setup: {data['setup']}")
                print(f"Delivery: {data['delivery']}")
        else:
            print(f"Failed to retrieve joke. Status code: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Network error occurred: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


def get_joke_by_category(category):
    """Get a random joke from a specific category

    Available categories: Programming, Misc, Dark, Pun, Spooky, Christmas
    """
    url = f"https://v2.jokeapi.dev/joke/{category}"

    try:
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            if data.get('error'):
                print(f"Error: {data.get('message', 'Unknown error')}")
                return

            print(f"\nCategory: {data['category']}")
            print("-" * 50)

            if data['type'] == 'single':
                print(f"Joke: {data['joke']}")
            else:  # twopart
                print(f"Setup: {data['setup']}")
                print(f"Delivery: {data['delivery']}")
        else:
            print(f"Failed to retrieve joke. Status code: {response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"Network error occurred: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    """Main function to demonstrate the joke API"""

    print("=" * 50)
    print("JokeAPI - Random Joke")
    print("=" * 50)
    get_random_joke()

    print("\n" + "=" * 50)
    print("JokeAPI - Programming Joke")
    print("=" * 50)
    get_joke_by_category("Programming")

    print("\n" + "=" * 50)
    print("JokeAPI - Pun Joke")
    print("=" * 50)
    get_joke_by_category("Pun")

    # Interactive mode
    print("\n" + "=" * 50)
    print("Interactive Mode")
    print("=" * 50)
    print("Available categories: Programming, Misc, Dark, Pun, Spooky, Christmas, Any")

    while True:
        category = input("\nEnter a category (or 'quit' to exit): ").strip()

        if category.lower() == 'quit':
            print("Thanks for using JokeAPI! Goodbye!")
            break

        if category:
            get_joke_by_category(category)
        else:
            print("Please enter a valid category.")


if __name__ == "__main__":
    main()