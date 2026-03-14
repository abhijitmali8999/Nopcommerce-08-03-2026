"""
Read common values from ini file
add config.ini file in 'configurations' folder
create 'readproperties.py' utility file under utilities package to read common data.
Replace hard coded values in login test case

"""

import configparser
config=configparser.RawConfigParser()
config.read(".\\Configration\\config.ini")

class Readconfig:
    @staticmethod
    def getApplicationUrl():
        url=config.get("Common info","baseurl")
        return url
    @staticmethod
    def getEmail():
        email=config.get("Common info","email")
        return email
    @staticmethod
    def getPassword():
        password=config.get("Common info","password")
        return password
