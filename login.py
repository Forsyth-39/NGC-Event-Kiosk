import mysql.connector, os, sys, time
from connection import conn

def login():
    print("Enter your Booking Reference number:")
    bookingReference = input("> ")
    referenceLength = len(bookingReference)
    firstThreeCharacters = bookingReference[:3]
    if referenceLength > 8 or referenceLength < 8:
        print("Invalid reference number. The booking reference you entered is an invalid length")
        exit()
    if not firstThreeCharacters.isalpha():
        print("Invalid reference number. The booking reference you entered is in an incorrect format")
        exit()
    return bookingReference