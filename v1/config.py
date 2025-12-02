

import os
import logging

from mongoengine import connect
from dotenv import load_dotenv

# connect("servicemanagement_db",host="localhost",port=27017)
logger=logging.getLogger()
load_dotenv()



#==================Logging Configuration==================#

# Create logger
logger = logging.getLogger("fastapi_logger")
logger.setLevel(logging.DEBUG)     # Enable ALL logs: DEBUG → CRITICAL


# Create console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.DEBUG)   # This also must allow debug


# Log format
formatter = logging.Formatter(
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

console_handler.setFormatter(formatter)


# Avoid duplicate handlers on reload
if not logger.handlers:
    logger.addHandler(console_handler)



connect(host=os.getenv("DATABASE_URL"))
logger.info("Connection build")
print("Connection build------------")



 














# import os
# import socket


# class Config:
#     def __init__(self, **kwargs) -> None:
#         self.ENVIRONMENT = kwargs["ENVIRONMENT"]
#         self.SERVICE_NAME = kwargs["SERVICE_NAME"]
#         self.SERVICE_DESCRIPTION = kwargs["SERVICE_DESCRIPTION"]
#         self.VERSION = kwargs["VERSION"]
#         self.SUBROUTE = kwargs["SUBROUTE"]
#         self.MY_IP = kwargs["MY_IP"]

#         self.DATABASE_NAME = kwargs["DATABASE_NAME"]
#         self.DATABASE_USERNAME = kwargs["DATABASE_USERNAME"]
#         self.DATABASE_PASSWORD = kwargs["DATABASE_PASSWORD"]
#         self.DATABASE_HOST = kwargs["DATABASE_HOST"]
#         self.DATABASE_AUTHENTICATION_SOURCE = kwargs["DATABASE_AUTHENTICATION_SOURCE"]


# config = Config(
#     ENVIRONMENT=os.getenv("ENVIRONMENT", "dev"),
#     SERVICE_NAME="device_management",
#     SERVICE_DESCRIPTION="service to manage device licensing and authentication in marketplace",
#     VERSION="0.0.1",
#     SUBROUTE="device",
#     DATABASE_NAME="device_management_db",
#     DATABASE_USERNAME=os.getenv("DATABASE_USERNAME", "redx"),
#     DATABASE_PASSWORD=os.getenv("DATABASE_PASSWORD", "XPp187QYjEjP5KP"),
#     DATABASE_HOST=os.getenv("DATABASE_HOST", "mongo"),
#     DATABASE_AUTHENTICATION_SOURCE=os.getenv("DATABASE_AUTHENTICATION_SOURCE", "admin"),
#     MY_IP=os.getenv("ip", "192.168.1.16"),

# )