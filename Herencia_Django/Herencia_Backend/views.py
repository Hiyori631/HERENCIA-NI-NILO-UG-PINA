from django.shortcuts import render
from django.http import JsonResponse

def website_description(request):
    return JsonResponse({"message": "Welcome to a culinary journey through memory and "
    "tradition. Here, every dish tells a story of heritage, family bonds, "
    "and the enduring flavors that connect generations. Join me as I honor "
    "Tatay's legacy and Mama Pines' warmth through food that nourishes "
    "both body and soul AJ."})
