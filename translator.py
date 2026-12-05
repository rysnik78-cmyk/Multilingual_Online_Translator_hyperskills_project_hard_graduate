import sys

import requests
from bs4 import BeautifulSoup

def save_to_file(word_to_translate, output):
    with open(f'{word_to_translate}.txt', 'w', encoding='utf-8') as f:
        f.write(output)

def get_translation_soup(direction, word_to_translate):
    headers = {'User-Agent': 'Mozilla/5.0 AppleWebKit/537.36 Chrome/93.0.4577.82 Safari/537.36'}
    url = f'https://www.linguee.com/{direction}/search?source=auto&query={word_to_translate}'
    page = requests.get(url, headers=headers)
    soup = BeautifulSoup(page.content, 'html.parser')
    if page.status_code != 200:
        print('Something wrong with your internet connection')
        quit()

    # print('Page status code:', page.status_code)
    return soup

def get_translations(soup):
    # Get translations
    translations = []
    for h3 in soup.select("h3.translation_desc"):
        trans_tag = h3.select_one("span.tag_trans a.dictLink")
        if trans_tag:
            # translations.append(trans_tag.text.strip(' !?').lower())
            translations.append(trans_tag.text.strip())
    return translations

def get_examples(soup):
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
    return examples

def main():
    args = sys.argv  # we get the list of arguments from command line
    # print('Arguments:', args)


    parameters = {'source_language': args[1].capitalize(), 'target_language': args[2].capitalize(), 'word_to_translate': args[3]}
    # print(parameters)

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

    source_language = parameters['source_language']
    input_target_language = parameters['target_language']
    word_to_translate = parameters['word_to_translate']
    if source_language not in languages_available:
        print('Sorry, the program doesn\'t support', source_language)
        exit()

    if input_target_language not in languages_available and input_target_language != 'All':
        print('Sorry, the program doesn\'t support', input_target_language)
        exit()



    # for index in range(len(languages_available)):
    #     if index == 0:
    #         print(languages_available[index])
    #     else:
    #         print(f'{index}. {languages_available[index]}')
    # print('Type the number of your language:')
    # source_language = languages_available[int(input())]
    # print("Type the number of a language you want to translate to or '0' to translate to all languages:")
    # target_language_number = int(input())
    # print('Type the word you want to translate:')
    # word_to_translate = input()
    # # word_to_translate = 'hello'

    target_languages = []
    # print(input_target_language)
    if input_target_language == 'All':
        target_languages.extend([x for x in languages_available[1:] if x != source_language])
    else:
        target_languages.append(input_target_language)
    output = ''
    unable_to_find_any_language = True
    for target_language in target_languages:
        # target_language = languages_available[target_language_number]
        direction = source_language.lower() + '-' + target_language.lower()
        # print(direction)
        translation_soup = get_translation_soup(direction, word_to_translate)
        translations = get_translations(translation_soup)
        output += f'\n\n{target_language} Translations:\n'
        if translations:
            unable_to_find_any_language = False
            for trans in translations:
                output += trans + '\n'
        else:
            output += 'No translation found' + '\n'
        output += f'\n{target_language.capitalize()} Example:\n'
        examples = get_examples(translation_soup)
        if examples:
            for i in range(len(examples) // 2):
                if i == 1:
                    break
                output += examples[2 * i] + '\n'
                output += examples[2 * i + 1] + '\n'
        else:
            output += 'No example found' + '\n'
    if unable_to_find_any_language:
        output = f'Sorry, unable to find {word_to_translate}'
    print(output)
    save_to_file(word_to_translate, output)

if __name__ == '__main__':
    main()


