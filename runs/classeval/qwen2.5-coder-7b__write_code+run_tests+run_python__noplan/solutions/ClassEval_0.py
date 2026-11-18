import logging
import datetime

class AccessGatewayFilter:
    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def filter(self, request):
        if self.is_start_with(request['path']):
            user = self.get_jwt_user(request)
            if user:
                self.set_current_user_info_and_log(user)
                return True
        return False

    def is_start_with(self, request_uri):
        return request_uri.startswith('/api') or request_uri.startswith('/login')

    def get_jwt_user(self, request):
        if 'Authorization' in request['headers']:
            token = request['headers']['Authorization'].get('jwt')
            if token and token == 'user1' + str(datetime.date.today()):
                return {'user': {'name': 'user1'}}
        return None

    def set_current_user_info_and_log(self, user):
        self.logger.info(f'User {user['name']} accessed the system from {user['address']}')