# Զամբյուղի քանակը բոլոր էջերի համար

def basket_count(request):
    count = request.session.get("count")
    return {
        "count": count
    }

#settings.py
    # TEMPLATES = [
        
    #             'context_processors': [
    #                 # ------
    #                 'index.context_processors.basket_count',
    #             ]
    # ]