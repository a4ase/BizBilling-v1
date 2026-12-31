from django.shortcuts import render

def index(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'index.html',{'saved_message':saved_message})

def dashboard(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'dashboard.html',{'saved_message':saved_message})


def expenses(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'expenses.html', {'saved_message': saved_message})

def expense_detail(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'expense_detail.html', {'saved_message': saved_message})


def employee_claims(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'employee_claims.html', {'saved_message': saved_message})

def create_claim(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'create_claim.html', {'saved_message': saved_message})

def approval_queue(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'approval_queue.html', {'saved_message': saved_message})

def expense_policies(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'expense_policies.html', {'saved_message': saved_message})




def gst(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'gst.html', {'saved_message': saved_message})


def tds(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'tds.html', {'saved_message': saved_message})


def tax_reports(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'tax_reports.html', {'saved_message': saved_message})


def tax_settings(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'tax_settings.html', {'saved_message': saved_message})

def budgets(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'budgets.html', {'saved_message': saved_message})


def forecasting(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'forecasting.html', {'saved_message': saved_message})


def variance_analysis(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'variance_analysis.html', {'saved_message': saved_message})


def approvals(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'approvals.html', {'saved_message': saved_message})


def companies(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request, 'companies.html', {'saved_message': saved_message})