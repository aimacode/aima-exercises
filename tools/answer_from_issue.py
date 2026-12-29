"""Turn an issue opened with the "Submit an answer" form
(.github/ISSUE_TEMPLATE/submit-answer.yml) into an answer file: write
markdown/<chapter>/exercises/ex_<k>/answers/answer-<login>.md, or
answer-<login>-<issue>.md if the first name is taken, for the workflow
.github/workflows/answer-from-issue.yml to commit.

The issue comes from the environment: ISSUE_BODY, ISSUE_NUMBER and
ISSUE_AUTHOR (the login of who opened it). The script writes to OUTDIR
pr-body.md when the issue is valid, or comment.md, which says why it is not,
and prints result=ok|invalid, with close=1 when the issue is to be closed
(an answer not in English), with path and title (of the commit and the pull
request) when ok, as key=value lines, to $GITHUB_OUTPUT if set, else stdout.

usage: python3 -I tools/answer_from_issue.py OUTDIR"""
import glob
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SITE = 'https://aimacode.github.io/aima-exercises'

# The body that GitHub makes of the form: one "### <label>" heading per field,
# in the order of the form, with "_No response_" for an empty field. The labels
# must match those of submit-answer.yml. Exercise and Display name are one-line
# inputs, so they cannot hold a heading; the Answer is the last field, so it is
# everything after its heading.
FORM = re.compile(
    r'\A\s*### Exercise[ \t]*\n+(?P<exercise>[^\n]*)\n+'
    r'### Display name[ \t]*\n+(?P<name>[^\n]*)\n+'
    r'### Answer[ \t]*\n+(?P<answer>.*)\Z', re.S)
NO_RESPONSE = '_No response_'
LOGIN = re.compile(r'\A[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})\Z')

CANNOT = "This issue can't be turned into a pull request: "
NOT_FORM = CANNOT + ("it doesn't have the fields of the answer form (Exercise, "
                     "Display name and Answer). To submit an answer, use the "
                     "Submit button on the exercise page.")
BAD_EXERCISE = CANNOT + ("the Exercise field doesn't name an exercise of this "
                         "site. Use the Submit button on the exercise page.")
NO_ANSWER = CANNOT + "the Answer field is empty."
NOT_ENGLISH = CANNOT + ("the answers on this site are in English. Please "
                        "submit it again with the answer in English.")


def mostly_latin(text):
    """True when at most 10% of the letters of text are neither Latin nor
    Greek, the test for an answer in English: formulas and code are Latin
    (or Greek), so prose in another script shows even next to much code. The
    answers already on the site stay under 5%."""
    letters = [c for c in text if c.isalpha()]
    other = sum(not unicodedata.name(c, '').startswith(('LATIN', 'GREEK'))
                for c in letters)
    return 10 * other <= len(letters)


def exercises():
    """canonical_id -> (folder, title, permalink), from the exercise pages."""
    found = {}
    pattern = os.path.join(ROOT, 'markdown', '*', 'exercises', '*', 'index.md')
    for page in glob.glob(pattern):
        with open(page, encoding='utf-8') as f:
            fm = f.read().split('---\n', 2)[1]
        fields = dict(re.findall(r'^(\w+): *(.*?) *$', fm, re.M))
        cid = fields['canonical_id']
        assert cid not in found, (cid, page)
        found[cid] = (os.path.dirname(page), fields['title'], fields['permalink'])
    return found


def display_name(raw, login):
    """One line of at most 100 characters, no control characters and no < >
    (the answers are rendered as HTML), or the login if nothing is left."""
    name = ''.join(c for c in raw if unicodedata.category(c)[0] != 'C'
                   and c not in '<>')
    name = ' '.join(name.split())[:100].strip()
    return login if name in ('', NO_RESPONSE) else name


def yaml_scalar(s):
    """s as written in the front matter: plain like the answers written by
    hand when that reads back as the same string, else double-quoted (a JSON
    string is a valid YAML double-quoted scalar)."""
    plain = re.fullmatch(r"[^\W\d_][\w .'-]*", s) and not s.endswith(' ')
    if plain and s.lower() not in ('y', 'yes', 'n', 'no', 'true', 'false',
                                   'on', 'off', 'null'):
        return s
    return json.dumps(s, ensure_ascii=False)


def main():
    outdir = sys.argv[1]
    body = os.environ['ISSUE_BODY'].replace('\r\n', '\n').replace('\r', '\n')
    issue = int(os.environ['ISSUE_NUMBER'])
    login = os.environ['ISSUE_AUTHOR']
    assert LOGIN.match(login), login

    def invalid(why, close=False):
        with open(os.path.join(outdir, 'comment.md'), 'w', encoding='utf-8') as f:
            f.write(why + '\n')
        return {'result': 'invalid', **({'close': '1'} if close else {})}

    m = FORM.match(body)
    if not m:
        return invalid(NOT_FORM)
    ex = exercises().get(m['exercise'].strip())
    if not ex:
        return invalid(BAD_EXERCISE)
    answer = m['answer'].strip('\n').rstrip()
    if answer.strip() in ('', NO_RESPONSE):
        return invalid(NO_ANSWER)
    if not mostly_latin(answer):
        return invalid(NOT_ENGLISH, close=True)
    folder, title, permalink = ex
    name = display_name(m['name'], login)

    answers = os.path.join(folder, 'answers')
    path = os.path.join(answers, f'answer-{login}.md')
    if os.path.exists(path):
        path = os.path.join(answers, f'answer-{login}-{issue}.md')
    os.makedirs(answers, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f'---\nName: {yaml_scalar(name)}\n---\n{answer}\n')

    with open(os.path.join(outdir, 'pr-body.md'), 'w', encoding='utf-8') as f:
        f.write(f'Adds the answer of @{login} to [{title}]({SITE}{permalink}), '
                f'submitted in #{issue}.\n\nCloses #{issue}\n')
    return {'result': 'ok',
            'path': os.path.relpath(path, ROOT),
            'title': f'Add an answer to {title[0].lower()}{title[1:]}'}


if __name__ == '__main__':
    out = main()
    lines = ''.join(f'{k}={v}\n' for k, v in out.items())
    if os.environ.get('GITHUB_OUTPUT'):
        with open(os.environ['GITHUB_OUTPUT'], 'a', encoding='utf-8') as f:
            f.write(lines)
    else:
        sys.stdout.write(lines)
