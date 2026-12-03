'''
File: CreateShow.py
Project: DevOps
Author: Dylan Greene
Created: 15/10/2026
Copyright (c) 2026 Dylan Greene
'''

from pathlib import Path
import sqlite3
import hashlib
import logging
log = logging.getLogger(__name__)
# database path
DB_PATH = (
    Path(__file__).resolve().parents[2]
    / "databases"
    / "mockDatabase.db"
)

# creates new show and adds show to database
def createShow(root, name, seasons, channel, creator, rating, userId):
    from frontEnd.MainPage import createMainPage
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO shows
                (user_id, name, seasons, channel, creator, rating)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (userId, name, seasons, channel, creator, rating)
        )

        conn.commit()

        print(
            f"Show '{name}' created successfully with {seasons} seasons, "
            f"channel '{channel}', creator '{creator}', and rating {rating}."
        )

        return True

    except sqlite3.Error as e:
        print(f"Error creating show: {e}")
        conn.rollback()
        return False

    finally:
        conn.close()
def editShow(showID, name, seasons, channel, creator, rating):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute(
        """
        UPDATE shows
        SET name = ?, seasons = ?, channel = ?, creator = ?, rating = ?
        WHERE id = ?
        """,
        (name, seasons, channel, creator, rating, showID)
    )
    
    conn.commit()
    conn.close()

    print(f"Show with ID '{showID}' updated successfully to name '{name}', {seasons} seasons, channel '{channel}', creator '{creator}', and rating {rating}.")
    createMainPage(root, userId)  # Call createMainPage after creating the show

# deletes show from database
def deleteShow(root,showID, userId):
    from frontEnd.MainPage import createMainPage
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
        
    cursor.execute(
        "DELETE FROM shows WHERE id = ?",
        (showID,)
    )
        
    conn.commit()
    conn.close()

    print(f"Show with ID '{showID}' deleted successfully.")
    createMainPage(root, userId)  # Call createMainPage after creating the show
