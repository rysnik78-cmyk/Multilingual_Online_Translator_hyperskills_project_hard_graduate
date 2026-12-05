import requests
from bs4 import BeautifulSoup


def clean(text):
    # output_text = ''
    # for char in text:
    #     if char not in '\n\r':
    #         output_text += char
    # output_text = ''.join(output_text.split('[...]'))
    # output_text = ' '.join(output_text.split('  ')[:])
    # # output_text = ' '.join(output_text.split('  ')[:])
    # return output_text
    return text



print('Type "en" if you want to translate from French into English, or "fr" if you want to translate from English into French:')
trans_direction = input()
# trans_direction = 'fr'
print('Type the word you want to translate:')
word_to_translate = input()
# word_to_translate = 'hello'
print(f'You chose "{trans_direction}" as the language to translate "{word_to_translate}".')
if trans_direction == 'fr':
    direction = 'english-french'
elif trans_direction == 'en':
    direction = 'french-english'
headers = {'User-Agent': 'Mozilla/5.0 AppleWebKit/537.36 Chrome/93.0.4577.82 Safari/537.36'}
url = f'https://www.linguee.com/{direction}/search?source=auto&query={word_to_translate}'
page = requests.get(url, headers=headers)
if page.status_code == 200:
    print('200 OK')

target_language = direction.split('-')[1]
print(f'\n{target_language.capitalize()} Translations:')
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

print(f'\n{target_language.capitalize()} Examples:')
examples = []
# # upper examples
# upper_examples = soup.select_one("div.lemma.singleline")
# example_tags = upper_examples.select("a.dictLink")
# for tag in example_tags:
#     if tag:
#         examples.append(clean(tag.text).strip())
# div = soup.css.select("div.wrap")
# for element in div:
#     for tag in element.select(".source_url, .source_url_spacer, .placeholder_begin2, .placeholder_end2, .placeholder_end"):
#         tag.decompose()
#     text = element.get_text("").strip()
#     examples.append(clean(text).strip())

# from stage 2
examples = []

# upper examples
# print('*')
# upper_examples = soup.select_one("div.lemma.singleline")
# # print('**')
# example_tags = upper_examples.select("a.dictLink")
# # print('***')
# for tag in example_tags:
#     # print(tag.text)
#     if tag:
#         examples.append(tag.text)


# # lower examples
# div = soup.css.select("div.wrap")
# for element in div:
#     for tag in element.select(".source_url, .source_url_spacer, .placeholder_begin2, .placeholder_end2, .placeholder_end"):
#         tag.decompose()
#     text = element.get_text("")
#     examples.append(text)


# FROM TEST
# Get examples from both exact and inexact matches
# examples = []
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
# print(examples)


for i in range(len(examples) // 2):
    print(examples[2 * i])
    print(examples[2 * i + 1] + '\n')
    if i == 10:
        break




