import logging
import datetime

class AccessGatewayFilter:
    def __init__(self):
        pass

    def is_start_with(self, request_uri):
        prefixes = ["/api", "/login"]
        return any(request_uri.startswith(prefix) for prefix in prefixes)

    def get_jwt_user(self, request):
        if 'headers' in request and 'Authorization' in request['headers']:
            auth_header = request['headers']['Authorization']
            if isinstance(auth_header, dict) and 'user' in auth_header and 'jwt' in auth_header:
                user_info = auth_header['user']
                jwt = auth_header['jwt']
                if jwt == user_info['name'] + str(datetime.date.today()):
                    return user_info
        return None

    def set_current_user_info_and_log(self, user):
        logging.info(f"Access granted for user: {user['name']}")

    def filter(self, request):
        if self.is_start_with(request['path']) and self.get_jwt_user(request) is not None:
            self.set_current_user_info_and_log(self.get_jwt_user(request))
            return True
        return False
