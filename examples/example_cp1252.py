import datetime

if __name__ == "__main__":
    """
    Prints the message "Chacun devrait avoir le droit de regarder les étoiles et de rêver."
    """
    
    stamp = datetime.datetime(year=2026, month=5, day=22, hour=20, minute=55)
    
    message = "Chacun devrait avoir le droit de regarder les étoiles et de rêver."
    
    author = "Starblessed"
    
    print(f"[{stamp}] - {message} ({author})")
