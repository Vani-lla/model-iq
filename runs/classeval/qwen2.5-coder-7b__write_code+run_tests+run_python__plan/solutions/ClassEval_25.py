import json

class CookiesUtil:
    def __init__(self, cookies_file):
        self.cookies_file = cookies_file
        self.cookies = None

    def _save_cookies(self):
        try:
            with open(self.cookies_file, 'w') as file:
                json.dump(self.cookies, file)
            return True
        except Exception as e:
            print(f'Error saving cookies: {e}')
            return False

    def load_cookies(self):
        try:
            with open(self.cookies_file, 'r') as file:
                self.cookies = json.load(file)
            return self.cookies
        except FileNotFoundError:
            return {}
        except Exception as e:
            print(f'Error loading cookies: {e}')
            return {}

    def get_cookies(self, response):
        if 'cookies' in response:
            self.cookies = response['cookies']
            self._save_cookies()
        return self.cookies
