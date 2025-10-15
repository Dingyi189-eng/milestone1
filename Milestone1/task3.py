from bs4 import BeautifulSoup
import sys

def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    tags = {tag.name for tag in soup.find_all()}
    print("All tags in document:", tags)

if __name__ == "__main__":
    main()
