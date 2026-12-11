from django.shortcuts import render
from .models import Worker, Client

def index_page(request):
    all_workers = Worker.objects.all()
    all_clients = Client.objects.all()
    return render(request, 'index.html', {'workers': all_workers, 'clients': all_clients})