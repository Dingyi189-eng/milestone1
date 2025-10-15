from bs4 import BeautifulSoup
import sys

def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    for b_tag in soup.find_all('b'):
        b_tag.name = 'blockquote'

    with open('output_blockquote.html', 'w', encoding='utf-8') as f:
        f.write(soup.prettify())

    print("Replaced all <b> tags with <blockquote>.")

if __name__ == "__main__":
    main()
