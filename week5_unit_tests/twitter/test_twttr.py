"""
This is the test file
In order to run this file the main file must be in the same directory
In terminal (Windows) write: py -m pytest test_twttr.py
"""

from twttr import shorten

def test_twitter():
    assert shorten("twitter") == 'twttr'

def test_facebook():
    assert shorten("facebook") == 'fcbk'

def test_telegram():
    assert shorten("telegram") == 'tlgrm'

def test_computer():
    assert shorten("computer") == 'cmptr'