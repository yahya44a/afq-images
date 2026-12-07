import json, html as H
FAQ_START = 1794900018488
def pb(t): return f'<!-- wp:paragraph -->\n<p><strong>{t}</strong></p>\n<!-- /wp:paragraph -->\n\n'
def p(t): return f'<!-- wp:paragraph -->\n<p>{t}</p>\n<!-- /wp:paragraph -->\n\n'
def h2(t): return f'<!-- wp:heading -->\n<h2 class="wp-block-heading">{t}</h2>\n<!-- /wp:heading -->\n\n'
def h3(t): return f'<!-- wp:heading {{"level":3}} -->\n<h3 class="wp-block-heading">{t}</h3>\n<!-- /wp:heading -->\n\n'
def _li(items): return ''.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)
def ul(items): return f'<!-- wp:list -->\n<ul class="wp-block-list">{_li(items)}</ul>\n<!-- /wp:list -->\n\n'
def ol(items): return f'<!-- wp:list {{"ordered":true}} -->\n<ol class="wp-block-list">{_li(items)}</ol>\n<!-- /wp:list -->\n\n'
def table(head, rows):
    th = ''.join(f'<th>{c}</th>' for c in head)
    tb = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<!-- wp:table -->\n<figure class="wp-block-table"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></figure>\n<!-- /wp:table -->\n\n'
def a(url, text): return f'<a href="{url}" target="_blank" rel="noreferrer noopener">{text}</a>'
def il(slug, title): return f'<a href="https://afqksa.com/{slug}/">{title}</a>'
def faq(start, qa):
    qs = []; secs = []
    for i, (q, ans) in enumerate(qa):
        fid = f'faq-question-{start + i}'
        qs.append({"id": fid, "question": [q], "answer": [ans], "jsonQuestion": q, "jsonAnswer": ans})
        secs.append(f'<div class="schema-faq-section" id="{fid}"><strong class="schema-faq-question">{q}</strong> <p class="schema-faq-answer">{ans}</p> </div>')
    return (h2('الأسئلة الشائعة') + '<!-- wp:yoast/faq-block ' + json.dumps({"questions": qs}, ensure_ascii=False) + ' -->\n'
            + '<div class="schema-faq wp-block-yoast-faq-block">' + ' '.join(secs) + '</div>\n<!-- /wp:yoast/faq-block -->\n\n')
def src(items):
    lis = ''.join(f'<li>{a(u, t)}</li>' for u, t in items)
    return f'<!-- wp:details -->\n<details class="wp-block-details"><summary>المصادر</summary><!-- wp:list -->\n<ul class="wp-block-list">{lis}</ul>\n<!-- /wp:list --></details>\n<!-- /wp:details -->'
def build(path, parts):
    open(path, 'w', encoding='utf-8').write(''.join(parts)); print(path, len(''.join(parts)))
