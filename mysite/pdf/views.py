from django.shortcuts import render,redirect
from .models import Profile
import pdfkit
from django.http import HttpResponse
from django.template import loader
import io
# Create your views here.

def accept(request):
    if request.method=="POST":
        name=request.POST.get("name","")
        phone_no=request.POST.get("phone_no","")
        email=request.POST.get("email","")
        summary=request.POST.get("summary","")
        degree=request.POST.get("degree","")
        school=request.POST.get("school","")
        university=request.POST.get("university","")
        previous_work=request.POST.get("previous_work","")
        skills=request.POST.get("skills","")
        profile=Profile(name=name,phone_no=phone_no,email=email,summary=summary,degree=degree,school=school,university=university,previous_work=previous_work,skills=skills)
        profile.save()
        return redirect("list")
    return render(request,"pdf/accept.html")
    



def resume(request,id):
    profile=Profile.objects.get(pk=id)
    template=loader.get_template("pdf/resume.html")
    html=template.render({"profile":profile})
    options={
        "page-size":"Letter",
        "encoding":"UTF-8"
    }
    pdf=pdfkit.from_string(html,False,options)
    response=HttpResponse(pdf,content_type="application/pdf")
    response["Content-Disposition"]="attachment"
    return response

















    # return render(request,"pdf/resume.html",{"profile":profile})

def list(request):
    profile=Profile.objects.all()
    return render(request,"pdf/list.html",{"profiles":profile})

#   name=
#   phone_no
#   email
#   summary
#   degree
#   school
#   university
#   previous_work
#   skills