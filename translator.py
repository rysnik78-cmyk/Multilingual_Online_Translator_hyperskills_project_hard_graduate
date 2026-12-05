import requests
from bs4 import BeautifulSoup


def clean(text):
    output_text = ''
    for char in text:
        if char not in '\n\r':
            output_text += char
    output_text = ''.join(output_text.split('[...]'))
    output_text = ' '.join(output_text.split('  ')[:])
    return output_text

print('Type "en" if you want to translate from French into English, or "fr" if you want to translate from English into French:')
trans_direction = input()
# trans_direction = 'fr'
print('Type the word you want to translate:')
word_to_translate = input()
# word_to_translate = 'hello'
print(f'You chose "{trans_direction}" as the language to translate "{word_to_translate}"')
if trans_direction == 'fr':
    direction = 'english-french'
elif trans_direction == 'en':
    direction = 'french-english'
headers = {'User-Agent': 'Mozilla/5.0 AppleWebKit/537.36 Chrome/93.0.4577.82 Safari/537.36'}
url = f'https://www.linguee.com/{direction}/search?source=auto&query={word_to_translate}'
page = requests.get(url, headers=headers)
if page.status_code == 200:
    print('200 OK')
print('Translations')
soup = BeautifulSoup(page.content, 'html.parser')
# print(soup.prettify())
'''
# p2 = soup.find_all('a', {'class': 'dictLink'})
p2 = soup.css.select(".dictLink")
# print(p2)
translation_list = [p.text.rstrip(' !?') for p in p2]
print(translation_list)
'''
# Get translations
translations = []

for h3 in soup.select("h3.translation_desc"):
    trans_tag = h3.select_one("span.tag_trans a.dictLink")
    if trans_tag:
        translations.append(trans_tag.text.strip())
print(translations)

examples = []
# upper examples

# print('*')
upper_examples = soup.select_one("div.lemma.singleline")
# print(upper_examples)
# print('**')
example_tags = upper_examples.select("a.dictLink")
# print('***')
# print(example_tags)
for tag in example_tags:
    # print(tag.text)
    if tag:
        examples.append(tag.text.strip())
# print(examples)

# lower examples
div = soup.css.select("div.wrap")
for element in div:
    # print('***')
    # print(list(element))
    for tag in element.select(".source_url, .source_url_spacer, .placeholder_begin2, .placeholder_end2, .placeholder_end"):
        tag.decompose()
    text = element.get_text("")
    # print(text)

    # text = ''.join([t for t in text.split('\n') if t and t != '\r'])
    # print(text.strip())
    examples.append(text.strip())
    # output = ''
    # for tag in element:
    #     print(tag.text.strip())
    #     if '[...]' in tag.text.strip():
    #         continue
    #     elif '\n' in tag.text.strip():
    #         continue
    #     else:
    #         output += tag.text.strip()
    # print(output)

print(examples)
