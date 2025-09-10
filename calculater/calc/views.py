from django.shortcuts import render
from django.shortcuts import render

def calculator(request):
    result = None
    if request.method == "POST":
        try:
            num1 = float(request.POST.get("num1"))
            num2 = float(request.POST.get("num2"))
            operation = request.POST.get("operation")

            if operation == "add":
                result = num1 + num2
            elif operation == "subtract":
                result = num1 - num2
            elif operation == "multiply":
                result = num1 * num2
            elif operation == "divide":
                result = num1 / num2 if num2 != 0 else "Error (Divide by 0)"
        except Exception as e:
            result = f"Error: {str(e)}"

    return render(request, "calculator.html", {"result": result})

# Create your views here.
from django.shortcuts import render

def calculator(request):
    result = None
    if request.method == "POST":
        try:
            num1 = float(request.POST.get("num1"))
            num2 = float(request.POST.get("num2"))
            operation = request.POST.get("operation")

            if operation == "add":
                result = num1 + num2
            elif operation == "subtract":
                result = num1 - num2
            elif operation == "multiply":
                result = num1 * num2
            elif operation == "divide":
                result = num1 / num2 if num2 != 0 else "Error (Divide by 0)"
        except Exception as e:
            result = f"Error: {str(e)}"

    return render(request, "calculator.html", {"result": result})
from django.shortcuts import render

def calculator(request):
    result = "0"
    if request.method == "POST":
        expression = request.POST.get("expression")
        try:
            result = eval(expression)  # ⚠️ careful: only for demo
        except:
            result = "Error"
    return render(request, "calculator.html", {"result": result})
