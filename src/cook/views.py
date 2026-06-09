from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

recipes = [
    {
        'id' : 1 ,
        'name' : 'Matoke' ,
        'description':'This is a green banana stew popular in the western region'
    },


    {
        'id' : 2 ,
        'name': 'Mandazi' , 
        'description':'These are triangular deep-fried swahili doughnuts'

    },

    {
        'id' : 3,
        'name' : 'Githeri',
        'description':'This is one-pot meal made by boiling beans and maize corn',

    },

]

def home(request):
    return render(request, 'cook/home.html')

def recipe_list(request):
    return render(request, 'cook/recipe_list.html', {'recipes': recipes })

def recipe_detail(request):
    recipe = recipes [0]
    recipe = recipes [1]
    recipe = recipes [2]
    return render(request, 'cook/recipe_detail.html', {'recipes': recipes})