from bs4 import BeautifulSoup
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python task2.py <input_file>")
        return

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    for link in soup.find_all('a'):
        print(link)

if __name__ == "__main__":
    main()
