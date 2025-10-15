from bs4 import BeautifulSoup
import sys

def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    span_tag = soup.find('span')
    if span_tag:
        parent = span_tag.find_parent()
        print("Parent of first <span>:", parent.name)
    else:
        print("No <span> tag found.")

if __name__ == "__main__":
    main()
