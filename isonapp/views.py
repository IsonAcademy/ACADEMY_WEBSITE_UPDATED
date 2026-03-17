from django.shortcuts import render

# Create your views here.


#nav bar pages
def fnhome(re):
    return render(re,"index.html")
def fnabout(re):
    return render(re,"about.html")
def fngallery(re):
    return render(re,"gallery.html")
def fncontact(re):
    return render(re,"contact.html")
def fncourses(re):
    return render(re,"courses.html")


#courses function 

def fnautocad(re):
    return render(re,"autocad.html")
def fnrevit(re):
    return render(re,"revit.html")
def fnarcdesign(re):
    return render(re,"ArchitectureDesign_with_AITools.html")
def fndiparc(re):
    return render(re,"inter_des.html")
def fnbuss(re):
    return render(re,"busacc.html")
def fnaiml(re):
    return render(re,"Aiandml.html")
def fnbim_ai(re):
    return render(re,"bimAi.html")
def fndataanyl(re):
    return render(re,"dataany.html")
def fndatasci(re):
    return render(re,"datasci.html")
def fndigi_mark(re):
    return render(re,"digimark.html")
def fndfullsta_py(re):
    return render(re,"fullstapy.html")
def fnhumreso(re):
    return render(re,"humres.html")
def fnoffauto(re):
    return render(re,"offiauto.html")
def fnprodesi(re):
    return render(re,"prodesi.html")
def fnproj_prime(re):
    return render(re,"projprime.html")
def fnstruct_des(re):
    return render(re,"struct.html")