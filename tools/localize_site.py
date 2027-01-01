"""Regenerate checked-in translations: python tools/localize_site.py.

English site/index.html owns the layout. This optional, standard-library-only
helper translates text and accessible labels while preserving links, artwork,
published video titles and release versions. Pages needs no build step.
"""
import html
from html.parser import HTMLParser
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
URL = 'https://dasistein20.github.io/reVCS_Installer/'
LANGUAGES = ('pl', 'de', 'fr', 'es', 'tr', 'pt-BR', 'ru', 'vi')
LANGUAGE_PATHS = {code: code.lower() + '/' for code in LANGUAGES}
LANGUAGE_PATHS['en'] = ''
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())
STRINGS = json.loads((Path(__file__).parent / 'site-locales.json').read_text(encoding='utf-8'))


class LocalizedPage(HTMLParser):
    def __init__(self, language):
        super().__init__(convert_charrefs=True)
        self.language = language
        self.output = []
        self.stack = []
        self.in_notes = False

    def translate(self, value):
        clean = value.strip()
        if self.in_notes:
            return value
        if clean in STRINGS:
            left = value[:len(value) - len(value.lstrip())]
            right = value[len(value.rstrip()):]
            translated = STRINGS[clean][self.language]
            if not translated:
                return ''
            # A sentence may continue after a link where English starts a new one.
            if clean.startswith(('.', ',')) and translated[0].isalpha() and not left:
                left = ' '
            if translated.startswith(('.', ',')) and left == ' ':
                left = ''
            return left + translated + right
        if clean.startswith('Watch on YouTube: '):
            return STRINGS['Watch on YouTube'][self.language] + clean[len('Watch on YouTube'):]
        return value

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        if values.get('lang') == 'en' and 'release-notes' in (values.get('class') or '').split():
            self.in_notes = True
        if tag == 'svg' and 'viewbox' in values:
            values['viewBox'] = values.pop('viewbox')
        if tag == 'html':
            values['lang'] = self.language
        for name in ('aria-label', 'alt', 'title', 'data-play-label', 'data-play', 'data-pause', 'data-open', 'data-close', 'data-title'):
            if name in values:
                values[name] = self.translate(values[name])
        if tag == 'meta' and values.get('name', values.get('property', '')) in {
            'description', 'og:title', 'og:description', 'og:image:alt',
            'twitter:title', 'twitter:description', 'twitter:image:alt'
        }:
            values['content'] = self.translate(values['content'])
        if tag == 'meta' and values.get('property') == 'og:url':
            values['content'] = URL + LANGUAGE_PATHS[self.language]
        if tag == 'link' and values.get('rel') == 'canonical':
            values['href'] = URL + LANGUAGE_PATHS[self.language]
        if tag == 'a' and 'data-locale' in values:
            language = values['data-locale']
            values['href'] = '../' + LANGUAGE_PATHS[language] + 'index.html'
            values.pop('aria-current', None)
            if language == self.language:
                values['aria-current'] = 'page'
        for name in ('src', 'href', 'poster', 'data-src', 'data-mp4', 'data-webm'):
            value = values.get(name) or ''
            if value.startswith('assets/') or value.split('?', 1)[0] in ('styles.css', 'app.js'):
                values[name] = '../' + value
        self.output.append('<' + tag + ''.join(
            ' ' + name + ('' if value is None else '="' + html.escape(value, quote=True) + '"')
            for name, value in values.items()
        ) + '>')
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attributes):
        self.handle_starttag(tag, attributes)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        self.output.append('</' + tag + '>')
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        if tag == 'details':
            self.in_notes = False

    def handle_data(self, data):
        if self.stack[-1:] == ['summary'] and data.strip() == 'EN':
            data = data.replace('EN', self.language.upper())
        elif 'blockquote' in self.stack and data == '”':
            data = {'pl': '”', 'de': '“', 'fr': ' »', 'es': '»', 'tr': '”', 'pt-BR': '”', 'ru': '»', 'vi': '”'}[self.language]
        else:
            data = self.translate(data)
        self.output.append(html.escape(data, quote=False))

    def handle_decl(self, declaration):
        self.output.append('<!' + declaration + '>')

    def handle_comment(self, comment):
        self.output.append('<!--' + comment + '-->')


def main():
    source = (SITE / 'index.html').read_text(encoding='utf-8')
    for language in LANGUAGES:
        page = LocalizedPage(language)
        page.feed(source)
        page.close()
        if page.stack:
            raise ValueError(f'Unclosed elements in the English source: {page.stack}')
        target = SITE / LANGUAGE_PATHS[language] / 'index.html'
        target.parent.mkdir(exist_ok=True)
        target.write_text(''.join(page.output), encoding='utf-8', newline='\n')
        print('Generated', target.relative_to(ROOT))

    pages = {'en': URL, **{code: URL + LANGUAGE_PATHS[code] for code in LANGUAGES}}
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for location in pages.values():
        xml.extend(['  <url>', f'    <loc>{location}</loc>'])
        for code, href in {**pages, 'x-default': URL}.items():
            xml.append(f'    <xhtml:link rel="alternate" hreflang="{code}" href="{href}" />')
        xml.append('  </url>')
    xml.append('</urlset>')
    (SITE / 'sitemap.xml').write_text('\n'.join(xml) + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
