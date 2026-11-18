urlhandler = URLHandler('https://www.baidu.com/s?wd=aaa&rsv_spt=1#page')
assert urlhandler.get_scheme() == 'https'
assert urlhandler.get_host() == 'www.baidu.com'
assert urlhandler.get_path() == '/s?wd=aaa&rsv_spt=1#page'
assert urlhandler.get_query_params() == {'wd': 'aaa', 'rsv_spt': '1'}
assert urlhandler.get_fragment() == 'page'