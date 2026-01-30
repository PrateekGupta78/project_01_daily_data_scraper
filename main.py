from scraper import scrape_data
from save_to_csv import save_data

def main():
    data = scrape_data()
    save_data(data)
    print("Daily data saved successfully!")

if __name__ == "__main__":
    main()