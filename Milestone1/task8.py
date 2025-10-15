from bs4 import BeautifulSoup
import sys

def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    for img in soup.find_all('img'):
        print(img.get('src'))

if __name__ == "__main__":
    main()

