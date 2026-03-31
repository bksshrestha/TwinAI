from django.shortcuts import render
from django.http import FileResponse
from .forms import DatasetUploadForm
from .utils import generate_synthetic
import os

def upload_dataset(request):
    score =None
    if request.method =='POST':
        form = DatasetUploadForm(request.POST, request.FILES)
        if form.is_valid():
            file = request.FILES['file']
            file_path = f"media/uploads/{file.name}"
            with open(file_path, 'wb+') as destination:
                for chunk in file.chunks():
                    destination.write(chunk)

            #generate synthetic data
            synthetic_file, score = generate_synthetic(file_path)
            return render(request, 'result.html',{'score':score})
    else:
        form = DatasetUploadForm()
    return render(request, 'upload.html',{'form':form})

def download_synthetic(request):
    file_path ="media/outputs/synthetic_data.csv"
    return FileResponse(open(file_path,'rb'), as_attachment=True)
