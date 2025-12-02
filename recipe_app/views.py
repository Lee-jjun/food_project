from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Recipe
from .serializers import RecipeSerializer

def calculate_score(user_ing, recipe_ing):
    intersect = set(user_ing) & set(recipe_ing)
    return len(intersect) / len(recipe_ing) if recipe_ing else 0

class RecommendView(APIView):
    def post(self, request):
        user_ingredients = request.data.get("ingredients", [])
        all_recipes = Recipe.objects.all()
        
        scored = []
        for recipe in all_recipes:
            score = calculate_score(user_ingredients, recipe.ingredients)
            if score > 0:
                scored.append((score, recipe))
        
        scored.sort(reverse=True, key=lambda x: x[0])
        top_recipes = [r for _, r in scored[:5]]
        
        serializer = RecipeSerializer(top_recipes, many=True)
        return Response(serializer.data)

# 홈페이지 렌더링
def index(request):
    return render(request, 'recipe_app/index.html')