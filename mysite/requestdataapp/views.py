from django.core.files.storage import FileSystemStorage
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def process_get_view(request: HttpRequest) -> HttpResponse:
    context = {

    }
    return render(request, "requestdataapp/request-query-params.html", context)

def user_form(request: HttpRequest) -> HttpResponse:

    return render(request,"requestdataapp/user-bio-form.html")

def handle_file_upload(request: HttpRequest) -> HttpResponse:
    if request.method == "POST" and request.FILES.get("myfile"):
        myfile = request.FILES.get('myfile')
        if myfile.size > 1024:
            return render(request, 'requestdataapp/file-upload.html',
                          {"error": f"Файл слишком большой! Максимум 1024 Б"})
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        print("saved file", filename)
    return render(request,"requestdataapp/file-upload.html")
