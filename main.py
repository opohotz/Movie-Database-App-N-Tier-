#
# objecttier.py
# Builds Movie-related objects from data retrieved through 
# the data tier.
#
# Original author: Ellen Kidane and Prof. Joe Hummel
#
# Student: Anjali Viswan
# UIN: 672873636
# NetID: avisw2
#  03/03/2025
import sqlite3
import objecttier

         

def countStats(dbConn):
    #Count stats
        numMovies = objecttier.num_movies(dbConn)
        numReviews = objecttier.num_reviews(dbConn)

        if numMovies == -1 or numReviews == -1: #error check (negative nums)
            print("Error retrieving statistics.")
        else: #validated
            print("General Statistics:")
            formatted_number1 = f"{numMovies:,}" #Format to list
            formatted_number2 = f"{numReviews:,}"
            print(f"  Number of Movies: {formatted_number1}") #output list
            print(f"  Number of Reviews: {formatted_number2}")

def findPattern(dbConn):
    pattern = input(f"Enter the name of the movie to find (wildcards _ and % allowed): \n\n") #input pattern
    movies = objecttier.get_movies(dbConn, pattern) #call on connection

    if not movies:
            print("Number of Movies Found: 0\n") #no movies
    else:
            print("Number of Movies Found: " + str(len(movies)) + "\n") #output
            if ( len(movies) > 100 ): # too large case
                print("There are too many movies to display (more than 100). Please narrow your search and try again.")
            else:
                for movie in movies:
                    print(f"{movie.Movie_ID} : {movie.Title} ({movie.Release_Year})") #format 


def movieDetails(dbConn):
    movie_id = input("Enter a movie ID: \n") #prompt user
    details = objecttier.get_movie_details(dbConn, int(movie_id))  # 

    if details: #details output
            print(f"{details.Movie_ID} : {details.Title}")
            print(f"  Release date: {details.Release_Date}")
            print(f"  Runtime: {details.Runtime} (minutes)")
            print(f"  Original language: {details.Original_Language}")
            print(f"  Budget: ${details.Budget:,} (USD)")
            print(f"  Revenue: ${details.Revenue:,} (USD)")
            print(f"  Number of reviews: {details.Num_Reviews}")
            print(f"  Average rating: {details.Avg_Rating:.2f} (0-10)")
            if details.Genres:
                print(f"  Genres: {', '.join(details.Genres) + ', '}")
            else:
                print("  Genres: ")

            if details.Production_Companies:
                print(f"  Production companies: {', '.join(details.Production_Companies) + ', '}")
            else:
                print("  Production companies: ")

            print(f"  Tagline: {details.Tagline}\n")
    else:
            print("\nNo movie matching that ID was found in the database.")


def nMoviesAverage(dbConn):
    N = int(input("Enter a value for N: ")) #prompt
    if ( N <= 0):
        print("Please enter a positive value for N.\n") #negative error
        return
    min_reviews = int(input("Enter a value for the minimum number of reviews: ")) 
    if(min_reviews <= 0):
            print("Please enter a positive value for the minimum number of reviews.") #negative error
            return
    print("\n")
    top_movies = objecttier.get_top_N_movies(dbConn, N, min_reviews) # call list
    if not top_movies:
            print("No movies were found that fit the criteria.\n") # no movies error
    else:
            for movie in top_movies: # print n format list
                print(f"{movie.Movie_ID} : {movie.Title} ({movie.Release_Year}), Average rating = {movie.Avg_Rating:.2f} ({movie.Num_Reviews} reviews)")
         
def addReview(dbConn):
    rating = float(input("Enter a value for the new rating (0-10): ")) # rating prompt
    if (rating < 0 or rating > 10):
            print("Invalid rating. Please enter a value between 0 and 10 (inclusive).\n") # out of bounds error
            return
    movie_id = int(input("Enter a movie ID: ")) # prompt movie id
    success = objecttier.add_review(dbConn, movie_id, rating)  # call reviews
    if success:
            print("\nRating was successfully inserted into the database.\n") #valid
    else:
            print("\nNo movie matching that ID was found in the database.\n") # fail

def setTagline(dbConn):
     #prompt user
        tagline = input("Enter a tagline: ")
        movie_id = int(input("Enter a movie ID: "))
        success = objecttier.set_tagline(dbConn, movie_id, tagline)
        if ( success ): #pass
            print("\nTagline was successfully set in the database.\n")
        else: #fail
            print("\nNo movie matching that ID was found in the database.\n")

##################################################################  
#
# main
#
print("Project 2: Movie Database App (N-Tier)")
print("CS 341, Spring 2025")
print()
print("This application allows you to analyze various")
print("aspects of the MovieLens database.")
print()

####################### CONNECT TO DATABASE #############################
dbName = input("Enter the name of the database you would like to use: ") 
while dbName not in ['MovieLens-100K.db', 'MovieLens-26M.db']: #user input database
    print(f"Database '{dbName}' does not exist. Try again.") # Validate database
    dbName = input("Enter the name of the database you would like to use: ") 
# Connect to the database
dbConn = sqlite3.connect(dbName)
print("\nSuccessfully connected to the database!\n")

####################### DISPLAY MENU #############################

while True:
    print("Select a menu option: ")                       # --------------------------------- MAIN MENU

    print("  1. Print general statistics about the database") # ------------------------------- GENERAL STATS

    print("  2. Find movies matching a pattern for the name") # ------------------------------- MOVIE PATTERN

    print("  3. Find details of a movie by movie ID")         # ------------------------------- MOVIEID SEARCH

    print("  4. Top N movies by average rating, with a minimum number of reviews") # ---------- TOP-N BY AVG/MIN

    print("  5. Add a new review for a movie") # ---------------------------------------------- ADD REVIEW

    print("  6. Set the tagline of a movie")   # ---------------------------------------------- SET TAGLINE

    print("or x to exit the program.")         # ---------------------------------------------- EXIT PROGRAM
    
    cmd = input("Your choice --> ")            # ---------------------------------------------- USER INPUT
    print()

    if cmd == '1':  # GENERAL STATISTICS, num movies & ratings
         countStats(dbConn)
    elif cmd == '2':  # FIND MOVIES BY NAME PATTERN
         findPattern(dbConn)
    elif cmd == '3':  # GET MOVIE DETAILS
         movieDetails(dbConn)
    elif cmd == '4':  # TOP N MOVIES BY AVERAGE RATING
         nMoviesAverage(dbConn)
    elif cmd == '5':  # ADD A REVIEW
         addReview(dbConn)   
    elif cmd == '6':  # SET TAGLINE
         setTagline(dbConn)
    elif cmd.lower() == 'x':  # EXIT
         print("Exiting program.")
         dbConn.close()
         break
    else:
         print("I HAVE NOTHINGGGG") # thye have nothing
         dbConn.close()
         #cmd = printMenu()