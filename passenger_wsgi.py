import os
import sys

# Ścieżka do Twojej aplikacji na serwerze (będziemy musieli to zaktualizować po wgraniu na serwer)
sys.path.insert(0, os.path.dirname(__file__))

# Ustawienie pliku ustawień Django
os.environ['DJANGO_SETTINGS_MODULE'] = 'config.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()