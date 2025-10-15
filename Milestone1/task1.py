from bs4 import BeautifulSoup
import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python task1.py <input_file>")
        return

    file_path = sys.argv[1]
    with open(file_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    pretty_html = soup.prettify()

    with open('output_pretty.html', 'w', encoding='utf-8') as f:
        f.write(pretty_html)

    print("Prettified HTML written to output_pretty.html")

if __name__ == "__main__":
    main()
