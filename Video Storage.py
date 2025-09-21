** start of main.py **

def number_of_videos(video_size, video_unit, drive_size, drive_unit):
    
   
    
    if video_unit=="KB":
        CO=video_size*1000
    elif video_unit=="MB":
        CO=video_size*1000000
    elif video_unit=="GB":
        CO=video_size*1000000000
    else:
        return"Invalid video unit"

    if drive_unit=="GB":
        HO=drive_size*1000000000
    elif drive_unit=="TB":
        HO=drive_size*1000000000000
    else:
        return"Invalid drive unit"
    
    total=HO//CO




    return total

** end of main.py **

