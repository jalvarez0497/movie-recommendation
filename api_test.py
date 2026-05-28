"""
* Name         : file-name
* Author       : Jean Alvarez Robles
* Created      : Date
* Module       : 
* Topic        : 
* Description  : 
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""

from api.api_request import fetch_movie_details

result = fetch_movie_details("Inception")
print(result)