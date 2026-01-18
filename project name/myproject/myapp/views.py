from django.shortcuts import render
from myapp.models  import *

def  statuspage(request):
    statusdata1=ProjectModel.objects.filter(status='Pending')
    statusdata2=ProjectModel.objects.filter(status='Ongoing')
    statusdata3=ProjectModel.objects.filter(status='Completed')
    statusget=request.GET.get('status')

    if statusget:
        status_filter=ProjectModel.objects.filter(status=statusget)
    else:
        status_filter=ProjectModel.objects.all()

    context={
        'statusPending':statusdata1,
        'statusongoing':statusdata2,
        'statuscompleted':statusdata3,
        'statusget1':status_filter,
        'selectedstatus':statusget,
    }
    return  render(request,"statuspage.html",context)
