from django.shortcuts import render
from django.http import HttpResponse


from jinja import env


def test_view(request):
    template = env.get_template("test_file.jinja")
    return HttpResponse(template)
