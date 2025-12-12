from django.http import HttpResponse ,HttpResponseRedirect
from django.shortcuts import render ,redirect



def calculator(request):
    n = ''

    try:
        if request.method == "POST":
            n1 = eval(request.POST.get('num1'))
            n2 = eval(request.POST.get('num2'))
            opr = request.POST.get('opr')

            if opr == "+":
                n = n1 + n2
            elif opr == "-":
                n = n1 - n2
            elif opr == "/":
                n = n1 / n2
            elif opr == "*":
                n = n1 * n2
            else:
                n = "Invalid operation"
    except:
        n = "Invalid input"

    return render(request, "calculator.html", {'n': n})

   

