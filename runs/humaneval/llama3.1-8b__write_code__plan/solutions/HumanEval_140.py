import re

def fix_spaces(text):
    words = text.split()
    for i in range(len(words) - 1):
        if len(words[i]) > 0 and len(words[i + 1]) > 0 and words[i + 1].startswith('  '):
            words[i + 1] = words[i + 1].replace('  ', '-').lstrip()
        elif len(words[i]) > 0 and len(words[i + 1]) > 0 and words[i + 1].startswith('  '):
            words[i + 1] = words[i + 1].replace('  ', '-').lstrip()
        else:
            words[i + 1] = words[i + 1].replace('  ', '_').lstrip()
    return '_'.join(words)