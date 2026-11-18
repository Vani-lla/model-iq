def fix_spaces(text):
    return text.replace(' ', '_').replace('  ', '-')

fix_spaces('Example') == 'Example'
fix_spaces('Example 1') == 'Example_1'
fix_spaces(' Example 2') == '_Example_2'
fix_spaces(' Example   3') == '_Example-3'