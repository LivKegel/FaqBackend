import socket

# set true if livesystem
live_system = socket.gethostname()

if live_system == "TTWebserver":
    DEBUG = False
    #    DEBUG = True

    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.mysql",
            "NAME": "_qr_garantie",
            "USER": "_qr_garantie",
            "PASSWORD": "dssdsddsd",
            "HOST": "sdsdsdsd.atabase.azure.com",
            "PORT": "3306",
            "OPTIONS": {
                "sql_mode": "traditional",
                "connect_timeout": 10,
            },
        }
    }
else:
    DEBUG = True
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.mysql",
            "NAME": "Faq",
            "USER": "root",
            "PASSWORD": "",
            "HOST": "localhost",
            "PORT": "",
            "OPTIONS": {
                "sql_mode": "traditional",
                "connect_timeout": 50,
            },
        }
    }
