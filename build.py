"""python3 build.py: writes index.html and pt-BR/index.html. With --images, also the pictures, from ../academic-research/docs/images."""
import html
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = 'https://academic-research-app.github.io/'
REPO = 'https://github.com/academic-research-app/academic-research'
RELEASES = REPO+'/releases/latest'
VERSION = '1.5.0'
CSS = (HERE/'style.css').read_text(encoding='utf-8')
CMD_DEB = 'sudo apt install ./academic-research_*_all.deb'
CMD_PIPX = ('pipx install git+'+REPO, 'academic-research --install-launcher')

EN = dict(
    lang='en', path='', root='', og='en_US', other='Português', other_lang='pt-BR', other_path='pt-BR/',
    title='Academic Research: search your PDFs and cite them in LaTeX',
    description='Free Linux application that searches the full text of your PDFs, copies quotations to LaTeX with the right page, and checks every quotation of your manuscript.',
    skip='Skip to the content', main='Main', features='Features', install='Install', questions='Questions',
    guide='Guide', guide_url=REPO+'/blob/main/docs/guide.md', news='What’s new', code='Source code',
    badge=f'See what’s new in version {VERSION}',
    h1='The right quotation,<br>on the right page',
    lead='Search the full text of your PDFs, copy the passage as a finished LaTeX quotation, and check every quotation of your manuscript against the original.',
    download='Download for Linux', see='View source code', free='Free and open source, for Debian 13 and Ubuntu 25.04 or later.',
    alt_search='Main window: search results on the left and, on the right, the PDF open at the passage found, with the words highlighted',
    works='Fits the tools you already write with.',
    f_h='From the PDF to your bibliography', f_p='Find the passage, quote it, check it. Your reading and your writing stay in the same place.',
    copy_h='Copy a quotation that is ready to paste', copy_p='Select the sentence and press Ctrl+Shift+C. Broken lines and hyphens are joined, and LaTeX symbols are escaped.',
    alt_selection='A sentence selected in the PDF, with eight highlight colors and buttons to copy the quotation, copy the text or keep it in the basket',
    tex_h='Your citation command, with the key', tex_p='Choose \\autocite, \\footcite, \\citep or write your own. The key comes from your .bib file.',
    hl_h='Highlight as you read', hl_p='Eight colors, with your notes and themes, all in one list you can search. The highlights from Zotero are there too, and the PDF is not changed.',
    alt_hl='List of highlights in three colors, from two articles',
    para_h='Paraphrases beside the page', para_p='You see your sentence, the cited page and the words in common. The decision is yours.', para_a='In your text', para_b='On page 2',
    page_file='Page of the file', page_print='Printed page',
    diff_h='Differences, word by word', diff_p='When a quotation does not match, you see exactly what changed.',
    diff_a='In your text', diff_b='In the PDF',
    check_h='Check the whole manuscript', check_p='It reads your .tex files and tells you which quotations match, which cite another page and which differ from the original. It also finds copied sentences without quotation marks.',
    alt_check='List of quotations of a manuscript, with the status and the page of each one',
    ref_h='Complete the reference beside the source', ref_p='Missing authors, year, publisher or DOI are looked up in the PDF itself, with the page each one came from. Nothing goes to your .bib file before you confirm.',
    alt_ref='Form with the title, authors, year and DOI of an article, where each value was found, and the first page of the PDF beside it',
    src_h='Zotero, folders or both', src_p='Point to your folders, drag single PDFs or read your Zotero library.',
    src=('Zotero library', '~/Papers', '~/Thesis/sources', 'article.pdf'), src_kind=('collections included', 'folder', 'folder', 'single file'),
    own_h='Your research stays with you', own=[('No account', 'Install it and start reading.'), ('No network', 'Everything runs on your computer.'), ('No AI', 'It finds what is written in your PDFs. Nothing is generated.'), ('Nothing changed', 'Your PDFs, your Zotero library and your .tex files are only read.')],
    i_h='Install in one minute', deb_h='Debian 13, Ubuntu 25.04 or later',
    deb='Download the .deb file from the <a href="{r}">latest release</a>. In the folder where it was saved, run:', deb_after='It appears in the menu as Academic Research.',
    oth_h='Other Linux distributions', oth='You need Python 3.11 or later, <a href="https://pipx.pypa.io">pipx</a> and Poppler. The second command adds the application to the menu.',
    copy='Copy', copied='Copied',
    q_h='Questions', q_p='More details in the <a href="{g}">guide</a>.',
    q=[('Do I need Zotero?', 'No. You can choose one or more folders, add single PDFs, or use Zotero and folders together. The same PDF does not come in twice.'),
       ('Does it work with scanned PDFs?', 'Yes. The application reads the images with <a href="https://github.com/tesseract-ocr/tesseract">Tesseract</a>, on your computer, and then you can search, highlight and quote them. The PDF is not changed. Recognition makes mistakes, so check each quotation against the page.'),
       ('Which languages does the search cover?', 'Inflections work in English, Portuguese, Spanish, French, German and Italian, even in a mixed library. The interface is in English and Portuguese.'),
       ('Is a quotation that is not found wrong?', 'Not necessarily. It may come from another edition, another translation or a PDF with bad text. The application shows what it found, and you decide.'),
       ('Is there a version for Windows or macOS?', 'No, only for Linux.')],
    n_h='What’s new', n_p='Every change is in the <a href="{c}">full changelog</a>.',
    versions=[('1.5.0', 'December 24, 2026', ['Find sentences with the words of a PDF that were left without quotation marks.', 'Review the .bib file: missing data, mistakes, repeated works and works never cited.', 'Bring highlights of different works together by theme.', 'See which highlights and quotations are already in your text.']),
              ('1.4.0', 'December 24, 2026', ['Highlights, notes and basket are copied by themselves, and come back if the library file is damaged.', 'Read scanned PDFs with Tesseract, on your computer, to search and quote them.', 'Open the manuscript in your editor, at the line of the citation.', 'Save a report with what to correct and which cited works are missing.']),
              ('1.3.0', 'December 24, 2026', ['Highlight passages in eight colors, with notes, and find them later by word, color or work.', 'The highlights you made in Zotero appear in the same list.', 'See each paraphrase of your manuscript beside the cited page.', 'Printed page numbers are worked out from the table of contents, or from the number of a single page.']),
              ('1.2.1', 'December 23, 2026', ['New icon: a quotation mark that becomes the highlighted passage.', 'New address for the project. The old links still work.']),
              ('1.2.0', 'December 23, 2026', ['Choose folders with PDFs, subfolders included, or add single files.', 'Title, authors, year and DOI are read from the PDF itself.', 'Complete a reference in a form, with the PDF beside it and the page each value came from.', 'What you complete by hand is kept when a PDF is moved or renamed.']),
              ('1.1.1', 'December 23, 2026', ['Check the whole manuscript, one chapter or one cited work, and stop at any time.', 'Look for a single quotation in the whole library or in the works you choose.', 'Switch between manuscripts, also with several .bib files.', 'Large .bib files open much faster.']),
              ('1.0.0', 'December 23, 2026', ['First public version: search, reader, quotations for LaTeX and check of the manuscript.'])],
    cta_h='Start with the PDFs you already have', cta_p='Choose a folder or load your Zotero library, and search for the first passage.',
    foot_app='Application', foot_help='Help', foot_about='About', license='GPL-3.0-or-later license', issue='Report a problem', credits='Credits of this page',
    no_zotero='Not affiliated with Zotero.', pictures='Articles in the pictures',
)
PT = dict(
    lang='pt-BR', path='pt-BR/', root='../', og='pt_BR', other='English', other_lang='en', other_path='',
    title='Academic Research: pesquise seus PDFs e cite em LaTeX',
    description='Aplicativo gratuito para Linux que pesquisa no texto completo dos seus PDFs, copia citações para o LaTeX com a página certa e confere cada citação do seu manuscrito.',
    skip='Ir para o conteúdo', main='Principal', features='Recursos', install='Instalar', questions='Perguntas',
    guide='Guia', guide_url=REPO+'/blob/main/docs/guide.pt-BR.md', news='Novidades', code='Código-fonte',
    badge=f'Veja as novidades da versão {VERSION}',
    h1='A citação certa,<br>na página certa',
    lead='Pesquise no texto completo dos seus PDFs, copie a passagem como citação pronta em LaTeX e confira cada citação do seu manuscrito com o original.',
    download='Baixar para Linux', see='Ver o código-fonte', free='Gratuito e de código aberto, para Debian 13 e Ubuntu 25.04 ou mais novo.',
    alt_search='Janela principal: resultados da busca à esquerda e, à direita, o PDF aberto na passagem encontrada, com as palavras marcadas',
    works='Combina com as ferramentas que você já usa.',
    f_h='Do PDF à sua bibliografia', f_p='Encontre a passagem, cite e confira. A leitura e a escrita ficam no mesmo lugar.',
    copy_h='Copie a citação pronta para colar', copy_p='Selecione a frase e tecle Ctrl+Shift+C. As linhas e os hífens partidos são juntados, e os símbolos do LaTeX são protegidos.',
    alt_selection='Uma frase selecionada no PDF, com oito cores de grifo e botões para copiar a citação, copiar o texto ou guardar na cesta',
    tex_h='O seu comando de citação, com a chave', tex_p='Escolha \\autocite, \\footcite, \\citep ou escreva o seu. A chave vem do seu arquivo .bib.',
    hl_h='Grife enquanto lê', hl_p='Oito cores, com as suas anotações e temas, numa lista só, fácil de pesquisar. Os grifos do Zotero também estão lá, e o PDF não é alterado.',
    alt_hl='Lista de grifos em três cores, de dois artigos',
    para_h='Paráfrases ao lado da página', para_p='Você vê a sua frase, a página citada e as palavras em comum. A decisão é sua.', para_a='No seu texto', para_b='Na página 2',
    page_file='Página do arquivo', page_print='Página impressa',
    diff_h='Diferenças, palavra por palavra', diff_p='Quando uma citação não confere, você vê exatamente o que mudou.',
    diff_a='No seu texto', diff_b='No PDF',
    check_h='Confira o manuscrito inteiro', check_p='O aplicativo lê os seus arquivos .tex e mostra quais citações conferem, quais indicam outra página e quais diferem do original. Também acha frases copiadas que ficaram sem aspas.',
    alt_check='Lista das citações de um manuscrito, com a situação e a página de cada uma',
    ref_h='Complete a referência ao lado da fonte', ref_p='Autores, ano, editora ou DOI que faltam são procurados no próprio PDF, com a página de onde vieram. Nada vai para o seu .bib antes de você confirmar.',
    alt_ref='Ficha com título, autores, ano e DOI de um artigo, onde cada dado foi encontrado, e a primeira página do PDF ao lado',
    src_h='Zotero, pastas ou os dois', src_p='Aponte as suas pastas, arraste PDFs avulsos ou leia o seu acervo do Zotero.',
    src=('Acervo do Zotero', '~/Artigos', '~/Tese/fontes', 'artigo.pdf'), src_kind=('com as coleções', 'pasta', 'pasta', 'PDF avulso'),
    own_h='A sua pesquisa fica com você', own=[('Sem conta', 'É só instalar e começar a ler.'), ('Sem internet', 'Tudo acontece no seu computador.'), ('Sem IA', 'Ele encontra o que está escrito nos seus PDFs. Nada é gerado.'), ('Nada é alterado', 'Os PDFs, o Zotero e os arquivos .tex são só lidos.')],
    i_h='Instale em um minuto', deb_h='Debian 13, Ubuntu 25.04 ou mais novo',
    deb='Baixe o arquivo .deb da <a href="{r}">versão mais recente</a>. Na pasta onde ele foi salvo, rode:', deb_after='Ele aparece no menu como Academic Research.',
    oth_h='Outras distribuições Linux', oth='São necessários o Python 3.11 ou mais novo, o <a href="https://pipx.pypa.io">pipx</a> e o Poppler. O segundo comando põe o aplicativo no menu.',
    copy='Copiar', copied='Copiado',
    q_h='Perguntas', q_p='Mais detalhes no <a href="{g}">guia</a>.',
    q=[('Preciso do Zotero?', 'Não. Você pode escolher uma ou mais pastas, adicionar PDFs avulsos ou usar o Zotero e as pastas juntos. O mesmo PDF não entra duas vezes.'),
       ('Funciona com PDFs digitalizados?', 'Sim. O aplicativo lê as imagens com o <a href="https://github.com/tesseract-ocr/tesseract">Tesseract</a>, no seu computador, e depois você pode pesquisar, grifar e citar. O PDF não é alterado. O reconhecimento erra às vezes: confira cada citação com a página.'),
       ('Em que idiomas a pesquisa funciona?', 'As flexões funcionam em português, inglês, espanhol, francês, alemão e italiano, mesmo num acervo misturado. A interface está em português e inglês.'),
       ('Uma citação não encontrada está errada?', 'Não necessariamente. Pode ser de outra edição, de outra tradução ou de um PDF com texto ruim. O aplicativo mostra o que encontrou, e você decide.'),
       ('Há versão para Windows ou macOS?', 'Não, só para Linux.')],
    n_h='Novidades', n_p='Todas as mudanças estão no <a href="{c}">histórico completo</a>, em inglês.',
    versions=[('1.5.0', '24 de dezembro de 2026', ['Ache frases com as palavras de um PDF que ficaram sem aspas.', 'Revise o arquivo .bib: dados que faltam, erros, obras repetidas e nunca citadas.', 'Reúna por tema os grifos de obras diferentes.', 'Veja quais grifos e citações já estão no seu texto.']),
              ('1.4.0', '24 de dezembro de 2026', ['Grifos, anotações e cesta têm cópia automática e voltam se o arquivo do acervo se danificar.', 'Leia PDFs digitalizados com o Tesseract, no seu computador, para pesquisar e citar.', 'Abra o manuscrito no seu editor, na linha da citação.', 'Salve um relatório com o que corrigir e quais obras citadas faltam.']),
              ('1.3.0', '24 de dezembro de 2026', ['Grife trechos em oito cores, com anotações, e ache depois por palavra, cor ou obra.', 'Os grifos que você fez no Zotero aparecem na mesma lista.', 'Veja cada paráfrase do seu manuscrito ao lado da página citada.', 'O número impresso das páginas é calculado pelo sumário ou a partir do número de uma única página.']),
              ('1.2.1', '23 de dezembro de 2026', ['Ícone novo: uma aspa que vira a passagem grifada.', 'Endereço novo do projeto. Os links antigos continuam funcionando.']),
              ('1.2.0', '23 de dezembro de 2026', ['Escolha pastas com PDFs, com as subpastas, ou adicione arquivos avulsos.', 'Título, autores, ano e DOI são lidos do próprio PDF.', 'Complete uma referência numa ficha, com o PDF ao lado e a página de onde veio cada dado.', 'O que você completa à mão é mantido quando um PDF muda de pasta ou de nome.']),
              ('1.1.1', '23 de dezembro de 2026', ['Confira o manuscrito inteiro, um capítulo ou uma obra citada, e pare quando quiser.', 'Procure uma única citação no acervo inteiro ou nas obras que você escolher.', 'Alterne entre manuscritos, também com vários arquivos .bib.', 'Arquivos .bib grandes abrem muito mais rápido.']),
              ('1.0.0', '23 de dezembro de 2026', ['Primeira versão pública: busca, leitor, citações para o LaTeX e conferência do manuscrito.'])],
    cta_h='Comece com os PDFs que você já tem', cta_p='Escolha uma pasta ou carregue o seu Zotero, e procure a primeira passagem.',
    foot_app='Aplicativo', foot_help='Ajuda', foot_about='Sobre', license='Licença GPL-3.0-or-later', issue='Relatar um problema', credits='Créditos desta página',
    no_zotero='Sem vínculo com o Zotero.', pictures='Artigos que aparecem nas imagens',
)
ARTICLES = [('Chen et al., <cite>Frontiers in Psychiatry</cite>, 2022', '10.3389/fpsyt.2022.798406'),
            ('Springer et al., <cite>PLOS ONE</cite>, 2023', '10.1371/journal.pone.0280080'),
            ('Guseva Canu et al., <cite>Scandinavian Journal of Work, Environment &amp; Health</cite>, 2021', '10.5271/sjweh.3935')]
# name of the picture: (screenshot, part of it, widths)
PICTURES = {'search': ('search', None, (1035, 2070)), 'search-narrow': ('search', (0, 65, 772, 905), (772,)),
            'selection': ('selection', (870, 280, 1610, 660), (740,)), 'check': ('check', (19, 436, 755, 674), (736,)), 'highlights': ('highlights', (14, 298, 754, 840), (740,)),
            'reference': ('bibliography', (0, 145, 1650, 1080), (825, 1650)), 'reference-narrow': ('bibliography', (0, 145, 950, 1080), (950,))}
ICONS = {'below': '<path d="M12 5v14m0 0 6-6m-6 6-6-6"/>', 'down': '<path d="M12 4v11m0 0 5-5m-5 5-5-5M5 20h14"/>', 'code': '<path d="m8 7-5 5 5 5m8-10 5 5-5 5"/>',
         'folder': '<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
         'file': '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zm0 0v5h5"/>',
         'library': '<path d="M5 4v16M10 4v16M14.5 5l5 14.5"/>', 'plus': '<path d="M12 5v14M5 12h14"/>'}


def icon(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def images():
    from PIL import Image
    for lang in ('en', 'pt-BR'):
        for name, (source, part, widths) in PICTURES.items():
            p = Image.open(HERE.parent/'academic-research'/'docs'/'images'/lang/f'{source}.png').convert('RGB')
            p = p.crop(part) if part else p
            for w in widths:
                p.resize((w, round(p.height*w/p.width)), Image.LANCZOS).save(HERE/'img'/f'{name}-{lang}-{w}.webp', quality=86, method=6)


def picture(t, name, alt, sizes='', first=False):
    from PIL import Image

    def files(n):
        return [(f'{t["root"]}img/{n}-{t["lang"]}-{w}.webp', w) for w in PICTURES[n][2]]

    def size(n):
        with Image.open(HERE/'img'/f'{n}-{t["lang"]}-{PICTURES[n][2][-1]}.webp') as p:
            return f'width="{p.width}" height="{p.height}"'
    several = f' srcset="{", ".join(f"{f} {w}w" for f, w in files(name))}" sizes="{sizes}"' if len(files(name)) > 1 else ''
    img = f'<img src="{files(name)[-1][0]}"{several} {size(name)} alt="{html.escape(alt)}" ' + ('fetchpriority="high">' if first else 'loading="lazy" decoding="async">')
    narrow = name+'-narrow'
    return img if narrow not in PICTURES else f'<picture><source media="(max-width: 44rem)" srcset="{files(narrow)[0][0]}" {size(narrow)}>{img}</picture>'


def command(t, *lines):
    return ''.join(f'<div class="command"><pre><code>{html.escape(x)}</code></pre><button type="button" data-done="{t["copied"]}" hidden>{t["copy"]}</button></div>' for x in lines)


def section(content, name='', ident=''):
    return f'<section class="frame {name}"{f" id={chr(34)}{ident}{chr(34)}" if ident else ""}>{content}</section>'


def page(t):
    gap = '<div class="frame gap" aria-hidden="true"></div>'
    home = (t['root'] or './')+t['path']
    download = f'<a class="button" href="{RELEASES}">{t["download"]}{icon("down")}</a>'
    source = f'<a class="button light" href="{REPO}">{t["see"]}{icon("code")}</a>'

    def cell(name, title, text, demo):
        return f'<article class="cell {name}"><div class="demo">{demo}</div><h3>{title}</h3><p>{text}</p></article>'
    tex = ('<pre class="tex"><code>``A large study in the United Kingdom found a significant increase in the prevalence of burnout among healthcare personnel\'\' '
           '<b>\\autocite[2]{chen2022relationships}</b></code></pre>')
    diff = (f'<dl class="diff" lang="en"><dt lang="{t["lang"]}">{t["diff_a"]}</dt><dd>the sample is <del>large enough</del> to perform planned analyses</dd>'
            f'<dt lang="{t["lang"]}">{t["diff_b"]}</dt><dd>The sample <ins>(N = 340)</ins> is <ins>sufficient</ins> to perform planned analyses</dd></dl>')
    para = (f'<dl class="diff" lang="en"><dt lang="{t["lang"]}">{t["para_a"]}</dt><dd>In the <mark>United Kingdom</mark>, <mark>healthcare personnel</mark> had <mark>burnout rates</mark> of 79%</dd>'
            f'<dt lang="{t["lang"]}">{t["para_b"]}</dt><dd>A large study in the <mark>United Kingdom</mark> found a significant increase in the prevalence of <mark>burnout</mark> among <mark>healthcare personnel</mark></dd></dl>')
    places = '<ul class="places">'+''.join(f'<li>{icon(i)}<span>{a}</span><small>{b}</small></li>' for i, a, b in zip(('library', 'folder', 'folder', 'file'), t['src'], t['src_kind']))+'</ul>'
    cells = (cell('wide', t['copy_h'], t['copy_p'], picture(t, 'selection', t['alt_selection'])) + cell('', t['tex_h'], t['tex_p'], tex)
             + cell('', t['diff_h'], t['diff_p'], diff) + cell('wide', t['check_h'], t['check_p'], picture(t, 'check', t['alt_check']))
             + cell('wide', t['hl_h'], t['hl_p'], picture(t, 'highlights', t['alt_hl'])) + cell('', t['para_h'], t['para_p'], para)
             + cell('', t['src_h'], t['src_p'], places) + cell('wide', t['ref_h'], t['ref_p'], picture(t, 'reference', t['alt_ref'], '(min-width: 64rem) 48rem, 92vw')))
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{html.escape(t['description'])}">
<link rel="canonical" href="{SITE}{t['path']}">
<link rel="alternate" hreflang="en" href="{SITE}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}pt-BR/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<link rel="icon" href="{t['root']}img/icon.svg" type="image/svg+xml">
<link rel="preload" href="{t['root']}fonts/geist-sans.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website">
<meta property="og:locale" content="{t['og']}">
<meta property="og:title" content="Academic Research">
<meta property="og:description" content="{html.escape(t['description'])}">
<meta property="og:url" content="{SITE}{t['path']}">
<meta property="og:image" content="{SITE}img/social-{t['lang']}.png">
<meta name="twitter:card" content="summary_large_image">
<style>
{CSS.replace('ROOT/', t['root'])}</style>
</head>
<body>
<a class="skip" href="#content">{t['skip']}</a>
<header><div class="bar">
<a class="brand" href="{home}"><img src="{t['root']}img/icon.svg" width="26" height="26" alt="">Academic Research</a>
<nav aria-label="{t['main']}"><a href="#features">{t['features']}</a><a href="#install">{t['install']}</a><a href="#questions">{t['questions']}</a><a href="{t['guide_url']}">{t['guide']}</a></nav>
<div class="end"><a href="{t['root'] or './'}{t['other_path']}" lang="{t['other_lang']}" hreflang="{t['other_lang']}">{t['other']}</a><a class="button small" href="{RELEASES}">{t['download']}</a></div>
</div></header>
<main id="content">
{section(f"""<div class="intro"><a class="badge" href="#news">{t['badge']}{icon('below')}</a>
<h1>{t['h1']}</h1><p class="lead">{t['lead']}</p>
<p class="actions">{download}{source}</p><p class="note">{t['free']}</p></div>
<figure class="window"><div class="title" aria-hidden="true">Academic Research<i></i></div>{picture(t, 'search', t['alt_search'], '(min-width: 76rem) 68rem, 92vw', True)}</figure>""", 'hero')}
{section(f'<p>{t["works"]}</p><ul><li>LaTeX</li><li>biblatex</li><li>natbib</li><li>Zotero</li><li>Better BibTeX</li></ul>', 'works')}
{gap}
{section(f'<div class="heading"><h2>{t["f_h"]}</h2><p>{t["f_p"]}</p></div><div class="cells">{cells}</div>', 'features', 'features')}
{gap}
{section(f'<div class="heading"><h2>{t["own_h"]}</h2></div><dl class="own">'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in t['own'])+'</dl>')}
{gap}
{section(f"""<div class="heading"><h2>{t['i_h']}</h2></div><div class="two">
<div><h3>{t['deb_h']}</h3><p>{t['deb'].format(r=RELEASES)}</p>{command(t, CMD_DEB)}<p>{t['deb_after']}</p></div>
<div><h3>{t['oth_h']}</h3><p>{t['oth']}</p>{command(t, *CMD_PIPX)}</div></div>""", 'install', 'install')}
{gap}
{section(f'<div class="heading"><h2>{t["q_h"]}</h2><p>{t["q_p"].format(g=t["guide_url"])}</p></div><div class="answers">'+''.join(f'<details name="questions"><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for q, a in t['q'])+'</div>', 'questions', 'questions')}
{gap}
{section(f'<div class="heading"><h2>{t["n_h"]}</h2><p>{t["n_p"].format(c=REPO+"/blob/main/CHANGELOG.md")}</p></div><div class="answers">'+''.join(f'<details{" open" if i < 2 else ""}><summary><span>{v} <small>{d}</small></span>{icon("plus")}</summary><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></details>' for i, (v, d, xs) in enumerate(t['versions']))+'</div>', 'questions', 'news')}
{gap}
{section(f'<h2>{t["cta_h"]}</h2><div><p>{t["cta_p"]}</p><p class="actions">{download}{source}</p></div>', 'cta')}
</main>
<footer class="frame"><div class="links">
<div><p>{t['foot_app']}</p><a href="{RELEASES}">{t['download']}</a><a href="#news">{t['news']}</a><a href="{REPO}">{t['code']}</a></div>
<div><p>{t['foot_help']}</p><a href="{t['guide_url']}">{t['guide']}</a><a href="{REPO}/issues">{t['issue']}</a></div>
<div><p>{t['foot_about']}</p><a href="{REPO}/blob/main/LICENSE">{t['license']}</a><a href="{t['root']}THIRD-PARTY.txt">{t['credits']}</a><span>{t['no_zotero']}</span></div>
<div class="articles"><p>{t['pictures']}</p>{''.join(f'<a href="https://doi.org/{doi}">{name}</a>' for name, doi in ARTICLES)}<a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></div>
</div><div class="giant" aria-hidden="true">Academic Research</div></footer>
<script>
for (const b of document.querySelectorAll('.command button')) {{
  if (!navigator.clipboard) break;
  const label = b.textContent;
  b.hidden = false;
  b.addEventListener('click', async () => {{
    await navigator.clipboard.writeText(b.previousElementSibling.textContent);
    b.textContent = b.dataset.done;
    setTimeout(() => b.textContent = label, 2000);
  }});
}}
</script>
</body>
</html>
'''


if '--images' in sys.argv:
    images()
for t in (EN, PT):
    (HERE/t['path']/'index.html').write_text(page(t), encoding='utf-8')
