'''
File: Cancel.py
Project: DevOps
Author: Dylan Greene
Created: 16/10/2026
Copyright (c) 2026 Dylan Greene
'''
# cancels function and returns to main page
import logging
log = logging.getLogger(__name__)
def cancel(root, userID):
    from frontEnd.MainPage import createMainPage

    createMainPage(root, userID)