from bs4 import BeautifulSoup
import sys

def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    for tag in soup.find_all(id=True):
        print(tag)

if __name__ == "__main__":
    main()
