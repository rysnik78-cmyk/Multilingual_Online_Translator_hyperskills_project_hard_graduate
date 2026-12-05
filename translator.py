import requests
from bs4 import BeautifulSoup


def main():
    languages_available = ['Hello, welcome to the translator. Translator supports:',
                           'German',
                           'English',
                           'Spanish',
                           'French',
                           'Japanese',
                           'Dutch',
                           'Polish',
                           'Portuguese',
                           'Romanian',
                           'Russian']
    for index in range(len(languages_available)):
        if index == 0:
            print(languages_available[index])
        else:
            print(f'{index}. {languages_available[index]}')
    print('Type the number of your language:')
    source_language = languages_available[int(input())]
    print('Type the number of language you want to translate to:')
    target_language = languages_available[int(input())]


    print('Type the word you want to translate:')
    word_to_translate = input()
    # word_to_translate = 'hello'

    # print(f'You chose "{trans_direction}" as the language to translate "{word_to_translate}".')
    direction = source_language.lower() + '-' + target_language.lower()
    # print(direction)
    # if trans_direction == 'fr':
    #     direction = 'english-french'
    # elif trans_direction == 'en':
    #     direction = 'french-english'
    headers = {'User-Agent': 'Mozilla/5.0 AppleWebKit/537.36 Chrome/93.0.4577.82 Safari/537.36'}
    url = f'https://www.linguee.com/{direction}/search?source=auto&query={word_to_translate}'
    # print(url)
    page = requests.get(url, headers=headers)
    # if page.status_code == 200:
    #     print('200 OK')

    print(f'\n{target_language} Translations:')
    soup = BeautifulSoup(page.content, 'html.parser')
    # print(soup.prettify())

    # Get translations
    translations = []
    for h3 in soup.select("h3.translation_desc"):
        trans_tag = h3.select_one("span.tag_trans a.dictLink")
        if trans_tag:
            # translations.append(trans_tag.text.strip(' !?').lower())
            translations.append(trans_tag.text.strip())
    print(*translations, sep='\n')

    # FROM TEST
    # Get examples from both exact and inexact matches
    print(f'\n{target_language.capitalize()} Examples:')
    examples = []
    for example_div in soup.select("div.example.line"):
        src = example_div.select_one("span.tag_s")
        # print(src.text)
        tgt = example_div.select_one("span.tag_t")
        # print(tgt.text)
        if src and tgt:
            examples.append(src.text.strip())
            examples.append(tgt.text.strip())

    # Inexact examples (phrases)
    inexact = soup.select_one("div.example_lines.inexact")
    if inexact:
        for lemma in inexact.select("div.lemma"):
            lemma_tag = lemma.select_one("span.tag_lemma a.dictLink")
            lemma_text = lemma_tag.text.strip() if lemma_tag else None
            trans_tag = lemma.select_one("span.tag_trans a.dictLink")
            trans_text = trans_tag.text.strip() if trans_tag else None
            if lemma_text and trans_text:
                examples.append(lemma_text)
                examples.append(trans_text)
    # print(examples)

    for i in range(len(examples) // 2):
        print(examples[2 * i])
        print(examples[2 * i + 1] + '\n')
        if i == 10:
            break

if __name__ == '__main__':
    main()


