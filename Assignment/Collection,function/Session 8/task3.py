"""Build a function book_movie_ticket(movie_name, seat_type='Regular', snacks=None) that 
prints a booking summary. Call the function using only positional arguments, only keyword arguments,
 and a mix of both to book tickets for 'Jawan' and 'Pathaan' with different seat types and snacks.
 <br><br><em><strong>Hint:</strong> Try calling book_movie_ticket('Jawan', snacks='Popcorn', seat_type='VIP')</em>"""

def book_movie_ticket(movie_name,seat_type='Regular',snack='none'):
    print("-----------Movie Booking tickets---------")
    print("Movie name :",movie_name)
    print("seat:",seat_type)
    if snack is None:
        print("Snacks: No snacks")
    else:
        print("Snacks:", snack)
    print("--------------------------------------------")

#1 positional argument
book_movie_ticket("Jawan","VIP","Popcorn")

#2 keyword argument
book_movie_ticket(movie_name='Pathaan', seat_type='VIP', snack='Pizza')

# 3. Mix of positional and keyword arguments
book_movie_ticket('Jawan',seat_type='VIP',snack='Popcorn')

# 4. Using default arguments
book_movie_ticket('Pathaan')
