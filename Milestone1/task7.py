from bs4 import BeautifulSoup
import sys

def main():
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    for p_tag in soup.find_all('p'):
        p_tag['class'] = 'test'

    with open('output_p_class.html', 'w', encoding='utf-8') as f:
        f.write(soup.prettify())

    print("Updated all <p> tags with class='test'.")

if __name__ == "__main__":
    main()
