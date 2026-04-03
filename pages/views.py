from django.views.generic import TemplateView

# Create your views here.
class HomePageView(TemplateView):
    template_name = "home.html"

class AboutPageView(TemplateView):
    template_name = "about.html" # Le pasas como argumento el nombre del template que quieres renderizar, en este caso about.html, que se encuentra en la carpeta templates.
